# My

[![tests](https://github.com/magiclois/My/actions/workflows/tests.yml/badge.svg)](https://github.com/magiclois/My/actions/workflows/tests.yml)

一个最小可运行的示例项目，作为本仓库的初始提交。

## 运行

```bash
python hello.py          # Hello, world!
python hello.py kqking   # Hello, kqking!
python hello.py --shout  # HELLO, WORLD!
python hello.py kqking --count 3 --shout  # 连续三行大写问候
```

## 测试

```bash
python -m unittest discover -s tests -v
```

依赖：仅需 Python 3.8+，无第三方包。

## 目录结构

```
.
├── hello.py              # 命令行的问候脚本
├── tests/test_hello.py   # 单元测试
├── .gitignore
└── README.md
```
