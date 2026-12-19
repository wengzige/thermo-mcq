# 运行环境与复现

讲解、推导和查阅 Markdown 无需安装 Python。命令均从仓库根目录运行。示例使用 Python 3.9+ 的 `python3` 命令，在 Windows 上可用 `py -3`。

| 任务 | 所需依赖 |
| --- | --- |
| 给定 K 的闪蒸、泡露点、理想气体性质变化、练习导出与评分 | Python 标准库 |
| `cubic` 和 `virial_density` 求根、计算自检 | NumPy |
| 完整数值回归 | NumPy 和 SciPy |
| 对照特定版本的自备 PDF 查页 | PyMuPDF（提供 `pymupdf` 模块） |

## 试算一次闪蒸

在仓库根目录运行 `python3 resources/calc.py --request examples/flash.json`。这个例子只需要标准库。

[示例](../examples/flash.json)给定进料摩尔分数 (0.5, 0.5) 和平衡比 K = (2, 0.5)。预期汽化率约为 0.5，液相组成约为 (0.3333, 0.6667)，气相组成约为 (0.6667, 0.3333)。结果仅对应给定 K 值。用自己的数据时，先按[计算接口说明](CONTRACT.md)核对单位和模型适用性。

## 数值计算与测试

需要完整数值检查时，推荐在虚拟环境中安装依赖。下列命令适用于 macOS 和 Linux。

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install numpy scipy
python resources/calc.py --self-test
python resources/regression.py
python scripts/test_mcq.py
python scripts/test_semantic.py
```

Windows PowerShell 可用 `py -3 -m venv .venv` 建立环境，并把后续命令中的 `python` 换成 `.\.venv\Scripts\python.exe`，无需激活。

每个测试程序输出 JSON。核对 `passed` 与 `total` 是否相等。前两组包含 41 项计算自检和 301 项回归，覆盖物理域、求根、积分、守恒、拒绝错误输入等。后两组检查练习数据、变序和评分逻辑。测试不调用模型，无法衡量模型的答题准确率。

## 可选的原页核对

若有合法取得的教材 PDF，可在虚拟环境中安装 PyMuPDF。将示例路径替换为自己的文件路径。

```bash
python -m pip install pymupdf
python resources/source-locator.py "/path/to/book.pdf" --printed-page 209
```

工具在本地核对[文件校验值](source-manifest.json)，仅对匹配的 382 页文件应用页码映射。不同扫描件或版本可能校验失败，此时按纸书页码、标题或图表编号手工查找。检索命中只说明找到可能的位置，引用前仍须检查原页。
