# -*- coding: utf-8 -*-
"""
InpGuard - 本地文本前置脱敏工具（基础免费版）
============================================================

技术栈：Python + PySide6
特性：
  - 全程本地运行，不联网、不上传任何原文，无后台剪贴板监听
  - 内置常用中文敏感信息正则规则，可单独勾选开关
  - 支持自定义敏感关键词，保存到本地 JSON，下次自动加载
  - 实时预览脱敏结果

免责声明：本工具仅为辅助筛查工具，不能保证检出全部敏感内容。
"""

import sys
import re
import json
from pathlib import Path

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
    QTextEdit, QPushButton, QGroupBox, QCheckBox, QTableWidget,
    QTableWidgetItem, QHeaderView, QDialog, QLabel, QMessageBox,
    QLineEdit, QDialogButtonBox
)
from PySide6.QtCore import Qt

# ===================== 配置常量 =====================

# 自定义关键词持久化文件（与程序/exe 同目录）
CONFIG_FILE = Path("rules_config.json")

# ===================== 内置正则规则 =====================
# 注意：列表顺序即匹配顺序，长的 / 复杂的规则放前面，
# 避免短规则（如手机号）先从长数字串里截走一段。
#
# 每条规则：
#   name     规则名称（界面展示）
#   pattern  编译后的正则
#   repl     命中后的占位符
#   enabled  默认是否启用

BUILTIN_RULES = [
    {
        "name": "18位身份证号",
        # 前后加 (?<!\d) / (?!\d)，避免从更长数字串中截取子串
        "pattern": re.compile(
            r"(?<!\d)[1-9]\d{5}(?:18|19|20)\d{2}"
            r"(?:0[1-9]|1[0-2])(?:0[1-9]|[12]\d|3[01])"
            r"\d{3}[\dXx](?!\d)"
        ),
        "repl": "[身份证]",
        "enabled": True,
    },
    {
        "name": "邮箱地址",
        "pattern": re.compile(
            r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
        ),
        "repl": "[邮箱]",
        "enabled": True,
    },
    {
        "name": "长串密钥 / API Key",
        # 32 位以上连续字母数字 / 下划线 / 连字符
        "pattern": re.compile(
            r"(?<![A-Za-z0-9_-])[A-Za-z0-9_-]{32,}(?![A-Za-z0-9_-])"
        ),
        "repl": "[密钥]",
        "enabled": True,
    },
    {
        "name": "中国大陆手机号",
        # 前后非数字断言，防止吃身份证、订单号等长数字中的一段
        "pattern": re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)"),
        "repl": "[手机号]",
        "enabled": True,
    },
]


# ===================== 关于弹窗 =====================

class AboutDialog(QDialog):
    """关于页面：项目名称、版本、免责声明。"""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("关于 InpGuard")
        self.setFixedSize(440, 280)

        layout = QVBoxLayout(self)

        text = QLabel(
            "<b>InpGuard 本地文本脱敏工具</b><br/>"
            "版本：基础免费版 v1.0.0<br/>"
            "技术：Python + PySide6<br/>"
            "<br/>"
            "<b>免责声明</b><br/>"
            "本工具仅为辅助筛查工具，不能保证检出全部敏感内容。<br/>"
            "工具全程本地运行，不会上传任何文本。<br/>"
            "使用者仍需自行复核脱敏结果，敏感信息泄露风险由使用者承担。"
        )
        text.setAlignment(Qt.AlignCenter)
        text.setWordWrap(True)
        layout.addWidget(text)

        btn_box = QDialogButtonBox(QDialogButtonBox.Ok)
        btn_box.accepted.connect(self.accept)
        layout.addWidget(btn_box)


# ===================== 关键词编辑弹窗 =====================

class CustomRuleDialog(QDialog):
    """新增 / 编辑自定义敏感关键词弹窗。"""

    def __init__(self, old_text: str = ""):
        super().__init__()
        self.setWindowTitle("自定义敏感关键词")
        self.setFixedSize(320, 130)

        layout = QVBoxLayout(self)
        self.input = QLineEdit(old_text)
        self.input.setPlaceholderText("输入需要替换的敏感关键词")
        layout.addWidget(self.input)

        btn_box = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        btn_box.accepted.connect(self.accept)
        btn_box.rejected.connect(self.reject)
        layout.addWidget(btn_box)

    def get_text(self) -> str:
        return self.input.text().strip()


# ===================== 主窗口 =====================

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("InpGuard - 本地文本脱敏工具")
        self.resize(1000, 650)

        # 内置规则（复制一份，避免改动全局常量）
        self.builtin_rules = [dict(rule) for rule in BUILTIN_RULES]
        # 自定义关键词列表
        self.custom_keywords: list[str] = []

        self._load_custom_rules()
        self._init_ui()
        self._refresh_table()

    # ---------- 界面搭建 ----------

    def _init_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        root = QVBoxLayout(central)

        # 顶部风险提示（显眼位置）
        tip = QLabel("⚠️ 提示：仅辅助筛查，不能保证全部敏感内容检出；本程序不上传任何文本")
        tip.setStyleSheet("color:#b32424; font-weight:bold;")
        root.addWidget(tip)

        # 主体：左输入 / 右输出
        h_main = QHBoxLayout()
        root.addLayout(h_main, stretch=1)

        group_input = QGroupBox("原始文本（粘贴在这里）")
        lay_input = QVBoxLayout(group_input)
        self.txt_input = QTextEdit()
        self.txt_input.textChanged.connect(self._on_text_change)
        lay_input.addWidget(self.txt_input)
        h_main.addWidget(group_input, stretch=1)

        group_out = QGroupBox("脱敏结果")
        lay_out = QVBoxLayout(group_out)
        self.txt_output = QTextEdit()
        self.txt_output.setReadOnly(True)
        lay_out.addWidget(self.txt_output)
        h_main.addWidget(group_out, stretch=1)

        # 按钮行
        btn_row = QHBoxLayout()
        self.btn_clear = QPushButton("清空")
        self.btn_clear.clicked.connect(self._clear_all)
        self.btn_copy = QPushButton("复制结果")
        self.btn_copy.clicked.connect(self._copy_result)
        self.btn_save = QPushButton("保存自定义规则")
        self.btn_save.clicked.connect(self._save_custom_rules)
        self.btn_about = QPushButton("关于")
        self.btn_about.clicked.connect(self._show_about)

        btn_row.addWidget(self.btn_clear)
        btn_row.addWidget(self.btn_copy)
        btn_row.addWidget(self.btn_save)
        btn_row.addStretch()
        btn_row.addWidget(self.btn_about)
        root.addLayout(btn_row)

        # 下方面板：内置规则开关 + 自定义关键词表格
        h_bottom = QHBoxLayout()
        root.addLayout(h_bottom)

        # 内置规则勾选框
        group_switch = QGroupBox("内置规则开关")
        lay_switch = QVBoxLayout(group_switch)
        self.rule_checkboxes: list[QCheckBox] = []
        for rule in self.builtin_rules:
            cb = QCheckBox(rule["name"])
            cb.setChecked(rule["enabled"])
            cb.stateChanged.connect(self._on_text_change)
            lay_switch.addWidget(cb)
            self.rule_checkboxes.append(cb)
        h_bottom.addWidget(group_switch)

        # 自定义关键词表格
        group_custom = QGroupBox("自定义敏感关键词（增删改）")
        lay_custom = QVBoxLayout(group_custom)
        self.table = QTableWidget()
        self.table.setColumnCount(1)
        self.table.setHorizontalHeaderLabels(["关键词"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        lay_custom.addWidget(self.table)

        table_btn = QHBoxLayout()
        btn_add = QPushButton("添加")
        btn_add.clicked.connect(self._add_custom_key)
        btn_edit = QPushButton("编辑")
        btn_edit.clicked.connect(self._edit_custom_key)
        btn_del = QPushButton("删除")
        btn_del.clicked.connect(self._del_custom_key)
        table_btn.addWidget(btn_add)
        table_btn.addWidget(btn_edit)
        table_btn.addWidget(btn_del)
        lay_custom.addLayout(table_btn)
        h_bottom.addWidget(group_custom)

    # ---------- 自定义关键词：读写 ----------

    def _load_custom_rules(self):
        """从本地 JSON 加载自定义关键词。"""
        if CONFIG_FILE.exists():
            try:
                with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                    data = json.load(f)
                self.custom_keywords = data.get("keywords", [])
            except Exception:
                # 配置损坏时不影响程序启动，回退为空列表
                self.custom_keywords = []

    def _save_custom_rules(self):
        """把自定义关键词保存到本地 JSON。"""
        data = {"keywords": self.custom_keywords}
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        QMessageBox.information(self, "保存成功", "自定义规则已保存到 rules_config.json")

    # ---------- 自定义关键词：表格操作 ----------

    def _refresh_table(self):
        self.table.setRowCount(len(self.custom_keywords))
        for idx, kw in enumerate(self.custom_keywords):
            self.table.setItem(idx, 0, QTableWidgetItem(kw))

    def _add_custom_key(self):
        dlg = CustomRuleDialog()
        if dlg.exec():
            text = dlg.get_text()
            if text and text not in self.custom_keywords:
                self.custom_keywords.append(text)
                self._refresh_table()
                self._on_text_change()

    def _edit_custom_key(self):
        row = self.table.currentRow()
        if row < 0:
            QMessageBox.warning(self, "提示", "请先选中一行")
            return
        dlg = CustomRuleDialog(self.custom_keywords[row])
        if dlg.exec():
            new_text = dlg.get_text()
            if new_text:
                self.custom_keywords[row] = new_text
                self._refresh_table()
                self._on_text_change()

    def _del_custom_key(self):
        row = self.table.currentRow()
        if row < 0:
            QMessageBox.warning(self, "提示", "请先选中一行")
            return
        del self.custom_keywords[row]
        self._refresh_table()
        self._on_text_change()

    # ---------- 脱敏核心逻辑 ----------

    def desensitize(self, raw: str) -> str:
        """先跑勾选的内置正则，再替换自定义关键词。"""
        text = raw

        # 内置正则：按列表顺序（长规则优先）
        for i, rule in enumerate(self.builtin_rules):
            if self.rule_checkboxes[i].isChecked():
                text = rule["pattern"].sub(rule["repl"], text)

        # 自定义关键词：直接字面替换
        for kw in self.custom_keywords:
            text = text.replace(kw, "[敏感词]")

        return text

    # ---------- 事件 ----------

    def _on_text_change(self):
        """输入或规则变化时，实时刷新右侧结果。"""
        self.txt_output.setPlainText(self.desensitize(self.txt_input.toPlainText()))

    def _clear_all(self):
        self.txt_input.clear()
        self.txt_output.clear()

    def _copy_result(self):
        QApplication.clipboard().setText(self.txt_output.toPlainText())
        QMessageBox.information(self, "已复制", "脱敏结果已复制到剪贴板")

    def _show_about(self):
        AboutDialog().exec()


# ===================== 入口 =====================

def main():
    app = QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
