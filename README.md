# pairwise-longform-tts-stitch

## 领域

应用开发

## 主题

长文本语音合成与拼接

## 说明

分段按语义边界、失败按整段重试、拼接按采样对齐。

## 目录

- `ai/__init__.py`
- `ai/longtts.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_longtts.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
