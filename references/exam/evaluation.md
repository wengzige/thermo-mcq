# 按章练习与离线评分

两组自编练习均覆盖 11 章，附参考判定。日常解题时不要查阅答案键。想在对话中练习，可直接让助手按章出题，等自己回答后再看解释。下面的命令适用于希望留存试卷和分数的读者。

在仓库根目录运行，使用 Python 3.9+ 标准库。导出和评分都拒绝覆盖已有文件。重复练习请换文件名和随机种子。

## 选择题

从 [55 道选择题](../../assets/assessment/questions.json)中抽取涉及第 4 或第 6 章的题，打乱题序和选项。去掉 `--chapters 4 6` 可导出全部 55 题。

```bash
python3 scripts/mcq_eval.py export --seed 42 --chapters 4 6 --out exam.json
```

用导出文件的实际 `exam_id`、题号与新选项字母填写 `answers.json`。下面只示意文件结构，增加题目时在数组内追加记录。需要选错误项时，`selected` 也按题干要求填写。确实因条件不足无法判断的选项放入 `unresolved`。

```json
{
  "exam_id": "复制本次试卷中的 exam_id",
  "answers": [
    {"id": "M15", "selected": ["A", "C"], "unresolved": []}
  ]
}
```

```bash
python3 scripts/mcq_eval.py grade --exam exam.json --answers answers.json --out score.json
```

`exact_selected_rate` 统计所选集合完全正确的题目比例，多选、漏选和未答均不得分。`exact_with_uncertainty_rate` 还要求待核选项一致。查看 `details` 可以定位多选和漏选的字母，再按 `rules` 回到[概念索引](concept-discriminators.md)。[参考解析](../../assets/assessment/keys.json)使用原始字母，变序后须按选项文本对应。

## 语义判断

[60 条命题](../../assets/assessment/semantic/questions.json)包含 18 组原句、同义改写、改变物理条件的变式，以及 6 条信息不足的命题。

```bash
python3 scripts/semantic_eval.py export --seed 42 --out semantic-exam.json
```

在 `semantic-answers.json` 中填写试卷 ID 和判断。T 表示成立，F 表示不成立，U 表示信息不足。

```json
{"exam_id": "复制本次试卷中的 exam_id", "judgments": {"S01a": "T", "S01b": "T", "S01c": "F"}}
```

```bash
python3 scripts/semantic_eval.py grade --exam semantic-exam.json --answers semantic-answers.json --out semantic-score.json
```

评分报告分别统计正确题数、同义命题和条件变式的成对正确数，以及未决判断。参考键是项目自编的教学材料。若用于模型评测，向受测端只提供导出的试卷，在隔离的评分端保留题库和参考键。练习得分不能推算真实考试成绩。
