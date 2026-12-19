# 一起改进 ThermoMCQ

发现一个漏掉的条件，就值得提一次 Issue。比如“节流一定等焓”在出口动能不可忽略时还成立吗？写清题目条件、你看到的结论，以及你认为应当怎么改。能给出推导、反例或可复现的输入就更好了。

## 可以从这些地方开始

- **修正概念**　先在[分章索引](references/exam/chapter-guide.md)找到知识点。若修改了带编号的规则，请同步更新[概念总表](references/exam/concept-discriminators.md)和对应章节。
- **增加练习**　优先提交自己编写的例题。附上适用条件和解析，指出改动哪个条件会让答案发生变化。
- **修复计算**　给出模型、单位、输入、预期结果和校验依据。能构造最小失败案例时，请一并提交回归测试。

## 提交改进

1. 在 GitHub 上 Fork 项目，创建分支。每次 Pull Request 尽量只解决一个问题。
2. 按改动运行[相关测试](resources/REQUIREMENTS.md)。纯文字修订可以只检查链接、符号和公式。
3. 在 Pull Request 里说明修改理由和验证结果。请勿上传教材扫描件、未获授权的题目或含个人信息的截图。

你保留自己贡献的权利。提交贡献表示你有权分享这些内容，并同意按[项目许可](LICENSE)中对应文件的条款提供该贡献。请保留[项目原有署名](LICENSE)及其他贡献者的署名，也欢迎用自己的 GitHub 用户名标注你的改进。

## 转载署名

分享改编版时，可以参考下面的写法，按实际情况补充贡献者和修改内容。

> 本版基于 [ThermoMCQ](https://github.com/wengzige/thermo-mcq) 改编。原项目由 [@wengzige](https://github.com/wengzige) 设计和搭建，Jiahe Chen（[@kiritokazuto-001](https://github.com/kiritokazuto-001)）提供部分习题材料并结合习题对 Skill 进行了调优。
>
> 本版由 ______ 修改，主要改动为 ______。学习资料采用 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)，代码许可随附。
