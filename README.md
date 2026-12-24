<p align="center"><img src="assets/jiba.gif" alt="羁吧" width="660"></p>

# 羁吧 · Sigema Harness

**简体中文** | [English](README_EN.md)

**一个足够抽象的开源智能体运行框架。**

## 简介

羁吧（Sigema Harness），又称四革马，是一个开源智能体运行框架。

市面上已经有许多优秀的 Agent Harness，但我们可以比较容易地注意到，中文世界仍然缺少一个令人满意的 Harness 译名。

那我们就先查一下字典吧。

## Harness 到底应该怎么翻译？

[《剑桥词典》](https://dictionary.cambridge.org/dictionary/english/harness)中，Harness 作名词可指挽具，作动词可指给马套上挽具，也可指控制并利用某种力量。

东汉许慎在[《说文解字》](https://dict.variants.moe.edu.tw/dictView.jsp?ID=34498&la=0)中对「羁」的解释是：

> 马络头也。

[《现代汉语词典》（第 7 版）](https://dict.cucldk.com/?w=%E7%BE%81)中，「羁」的释义包括：

> 羁（jī）〈书〉  
> ① 马笼头：无羁之马。  
> ② 拘束：羁绊｜放荡不羁。  
> ③ 停留；使停留：羁旅｜羁留。

从本义到引申义，「羁」可能是汉语中最贴近 Harness 的一个字。

**这是本项目目前最主要的竞争优势。**

## 项目命名

### 为什么叫 Sigema？

把「羁」字拆开来读：

<p align="center"><strong>四　革　马</strong><br>Si　Ge　Ma</p>

连起来就是 Sigema。

### 为什么叫羁吧？

「羁」，Harness 在汉语中最为贴切的单字对应。

「吧」，现代汉语语气助词，表示建议或商量。

二者结合，构成了本项目对于智能体运行框架选型的建议。

**用羁吧。**

## 设计理念

### 拒绝过度抽象

名字已经足够抽象了。

## 技术架构

羁吧采用 **Jointly Integrated and Bloated Architecture（JIBA，联合一体化膨胀架构）**。

也可以叫 **Jumbo Inline Block Architecture（JIBA，巨型行内块架构）**。

我们把智能体循环、工具调用、执行审批和暂停恢复全部集成在了[同一行代码](jiba.py#L1)里。

随着功能的增加，JIBA 会自然膨胀。由于只支持横向扩展，它只会变长，不会换行。

这是正常的生理……设计现象。

目前全长 **724 个字符**。建议关闭自动换行后查看。

## 开发进度

- [x] 确定项目名称
- [x] 查阅相关文献
- [x] 明确核心竞争优势
- [x] 确定设计理念
- [x] 创建 GitHub 仓库
- [x] 编写 README
- [x] 写代码

## 常见问题

### 已经有这么多智能体框架了，为什么还要开发一个？

因为我想到了一个很好的名字。

### 羁吧目前的成熟度如何？

命名方面相当成熟。

### 羁吧与其他智能体框架相比有什么优势？

请参阅[本文第二节](#harness-到底应该怎么翻译)。

## 参与贡献

如果你觉得这个项目太抽象，欢迎提交 Issue。

如果你觉得还不够，欢迎提交 Pull Request。

<p align="center"><img src="assets/hearts.gif" alt="" width="510"></p>

## 致谢

感谢所有为智能体技术发展作出贡献的开源社区与开发者。

以及许慎。
