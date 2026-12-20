# -*- coding: utf-8 -*-
"""命令行入口：python -m objoke

    python -m objoke                    随机讲个笑话
    python -m objoke --rant             随机吐槽
    python -m objoke --luck             今日玄学
    python -m objoke --list             列出奇怪代码
    python -m objoke three_body         打印某段奇怪代码
    python -m objoke --weird            随机抽一段奇怪代码
    python -m objoke --save three_body .  导出到指定目录
    python -m objoke --open three_body  用默认程序打开
    python -m objoke --run rocket_exe   直接跑
"""

import sys

from . import (__version__, info, random_emoji, random_joke, random_luck,
               random_rant)
from . import experiments


def _usage():
    print(__doc__)


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv:
        print(random_joke())
        return 0

    a = argv[0]

    if a in ("-h", "--help", "help"):
        _usage()
    elif a in ("-v", "-V", "--version"):
        print(info())
    elif a == "--rant":
        print(random_rant())
    elif a == "--luck":
        print(random_luck())
    elif a == "--emoji":
        print(random_emoji())
    elif a == "--list":
        print(f"objoke.experiments v{experiments._load()['version']}")
        for key, title, kind in experiments.list(verbose=True):
            print(f"  [{kind:5}] {key:15} {title}")
    elif a == "--weird":
        print(experiments.weird())
    elif a in ("--save", "--open", "--run"):
        if len(argv) < 2:
            print(f"{a} 需要一个 key，先试试 --list")
            return 2
        key = argv[1]
        if a == "--save":
            dest = argv[2] if len(argv) > 2 else "."
            print(experiments.save(key, dest))
        elif a == "--open":
            print(experiments.open(key))
        else:
            experiments.run(key, argv[2:])
    elif a.startswith("-"):
        _usage()
        return 2
    else:
        print(experiments.show(a))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
