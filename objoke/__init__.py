# -*- coding: utf-8 -*-
"""
objoke - 一个正经的玩笑库
A serious joke library for programmers.

v0.1.0 起：除了原来的笑话模块，还多了一个 `objoke.experiments` 子模块，
用来收纳作者本人写的各种奇怪/实验性代码（小游戏、模拟器、C 程序……）。
实验代码仅供娱乐学习，不保证稳定，不适合生产环境。
"""

__version__ = "0.1.0"
__author__ = "oiiaio-web"

import random

from . import experiments  # noqa: F401  （奇怪代码仓库，随包发布）

# ========== 程序员笑话 ==========
JOKES = [
    "为什么程序员分不清万圣节和圣诞节？因为 Oct 31 == Dec 25。",
    "C语言程序员最讨厌两件事：1. 内存泄漏 2. 内存泄漏",
    "为什么Java程序员要戴眼镜？因为他们不会 C#。",
    "有10种人：懂二进制的，和不懂二进制的。",
    "程序员的妻子让丈夫去买一斤包子，如果看到卖西瓜的，就买两个。结果丈夫买回来两个包子，因为看到了卖西瓜的。",
    "一个SQL语句走进一家酒吧，走到两张桌子前问：我可以 JOIN 你们吗？",
    "为什么Python程序员不用C？因为他们不想管理内存。",
    "程序员最讨厌的两件事：1. 写文档 2. 别人不写文档",
    "bug 不叫 bug，叫 feature。",
    "代码能跑就行，别动它。",
]

# ========== 程序员吐槽 ==========
RANTS = [
    "这个需求做不了，除非加钱。",
    "我写的代码，三天后我自己都看不懂。",
    "在我电脑上能跑啊。",
    "这不是 bug，这是 feature。",
    "代码没写注释，等于没写。",
    "写完这段代码，我就重构。",
    "为什么代码要写注释？因为不写三个月后你就不认识自己了。",
    "加班是不可能加班的，这辈子都不可能加班的，只有靠改 bug 才能维持得了生活这样子。",
]

# ========== 程序员玄学 ==========
LUCK = [
    "今天适合写代码，不适合改需求。",
    "今天不宜上线，宜摸鱼。",
    "今天适合提交代码，不适合 code review。",
    "今天适合重构，不适合加功能。",
    "今天适合修 bug，不适合引进 bug。",
    "今天适合喝咖啡，不适合喝红牛。",
]

# ========== 表情包 ==========
EMOJIS = [
    "(╯°□°)╯︵ ┻━┻",
    "┬─┬ ノ( ゜-゜ノ)",
    "( ͡° ͜ʖ ͡°)",
    "¯\\_(ツ)_/¯",
    "(>_<)",
    "(T_T)",
    "orz",
    "_(:з」∠)_",
]

# ========== 主题笑话 ==========
THEMED_JOKES = {
    "C": [
        "C语言程序员最讨厌两件事：1. 内存泄漏 2. 内存泄漏",
        "为什么C语言程序员不用Python？因为他们觉得自己管内存更有成就感。",
    ],
    "Python": [
        "Python程序员最讨厌两件事：1. 缩进 2. 缩进",
        "Python 之禅：简单胜于复杂，但 pip install 的依赖关系胜于一切。",
    ],
    "Java": [
        "为什么Java程序员要戴眼镜？因为他们不会 C#。",
        "Java 的写法：Public static void main... 一行能写完的东西，非要三行。",
    ],
    "JavaScript": [
        "JavaScript 里 `[] + {}` 和 `{} + []` 结果不一样，这就是为什么大家都去学 TypeScript。",
        "`0.1 + 0.2 === 0.3` 是 false，但 `NaN === NaN` 也是 false，JS 就是这么反人类。",
    ],
}

# ========== 公开 API ==========

def random_joke():
    """随机返回一句程序员笑话"""
    return random.choice(JOKES)

def random_rant():
    """随机返回一句程序员吐槽"""
    return random.choice(RANTS)

def random_luck():
    """随机返回一句程序员玄学"""
    return random.choice(LUCK)

def random_emoji():
    """随机返回一个程序员表情"""
    return random.choice(EMOJIS)

def joke_about(topic):
    """根据主题返回笑话，支持 C / Python / Java / JavaScript"""
    if topic in THEMED_JOKES:
        return random.choice(THEMED_JOKES[topic])
    else:
        return f"暂时没有关于 {topic} 的笑话，你可以自己写一个！"

def info():
    """返回库的版本信息"""
    return f"objoke {__version__} - 一个正经的玩笑库"

# ========== 奇怪代码的快捷入口 ==========
# 等价于 objoke.experiments.xxx()，懒得写两级的时候用

def weird():
    """随机抽一段作者的奇怪代码（返回源码字符串）"""
    return experiments.weird()

def weird_list():
    """列出所有奇怪代码"""
    return experiments.list()

__all__ = [
    "random_joke", "random_rant", "random_luck", "random_emoji",
    "joke_about", "info", "weird", "weird_list", "experiments",
    "JOKES", "RANTS", "LUCK", "EMOJIS", "THEMED_JOKES",
    "__version__", "__author__",
]
