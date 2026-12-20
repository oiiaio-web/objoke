# -*- coding: utf-8 -*-
"""
objoke.experiments —— 奇怪代码仓库

笑话是给别人乐的，这里是作者自己写着玩、又舍不得丢掉的东西：
网页小游戏、算法可视化、控制台 C 程序……

用法速查
--------
>>> from objoke import experiments
>>> experiments.list()                 # 看有什么
>>> experiments.show("three_body")     # 直接拿源码
>>> experiments.get("three_body")      # 拿到磁盘上的真实文件路径
>>> experiments.open("three_body")     # 用默认浏览器/程序打开
>>> experiments.save("algo_race", ".") # 导出到当前目录
>>> experiments.run("rocket_exe")      # 跑起来（exe / py 才支持）
>>> experiments.weird()                # 随机抽一段

注意：exp 里的东西是实验性的，随时可能改、可能崩，不要用在生产里。
"""

import json
import os
import random
import shutil
import subprocess
import sys
import webbrowser
from pathlib import Path

__all__ = [
    "list", "names", "items", "get", "path", "show", "code",
    "weird", "save", "open", "run", "data_dir", "keys",
]

_PKG_DIR = Path(__file__).resolve().parent
_DATA_DIR = _PKG_DIR / "data"
_MANIFEST = _PKG_DIR / "manifest.json"

# kind -> 打开方式
_KIND_OPEN = {
    "html": "browser",
    "py": "python",
    "c": "editor",
    "exe": "system",
}

_cache = None


# ---------------- 内部工具 ----------------

def _load():
    """读取并缓存 manifest，同时校验数据文件是否存在"""
    global _cache
    if _cache is None:
        raw = json.loads(_MANIFEST.read_text(encoding="utf-8"))
        entries = []
        for it in raw.get("items", []):
            it = dict(it)
            it["path"] = _DATA_DIR / it["file"]
            entries.append(it)
        _cache = {"version": raw.get("version", ""), "note": raw.get("note", ""), "items": entries}
    return _cache


def _find(name):
    name = str(name).strip()
    for it in _load()["items"]:
        if it["key"] == name:
            return it
    # 也允许直接写文件名，宽松一点
    for it in _load()["items"]:
        if it["file"] == name or os.path.splitext(it["file"])[0] == name:
            return it
    raise KeyError(f"没有叫 {name!r} 的奇怪代码，用 experiments.list() 看看有哪些")


# ---------------- 查询 ----------------

def list(verbose=False):
    """列出所有奇怪代码。

    verbose=False 返回 key 列表；verbose=True 返回 [(key, title, kind)]。
    """
    items = _load()["items"]
    if verbose:
        return [(it["key"], it["title"], it["kind"]) for it in items]
    return [it["key"] for it in items]


# 兼容别名
names = list
keys = list


def items():
    """返回完整清单（list[dict]，含 key/title/kind/desc/path）"""
    return [dict(it) for it in _load()["items"]]


def data_dir():
    """返回数据目录（打包安装后的真实路径）"""
    return _DATA_DIR


# ---------------- 取文件 ----------------

def get(name):
    """返回该奇怪代码在磁盘上的绝对路径（Path）"""
    it = _find(name)
    p = it["path"]
    if not p.exists():  # 极端情况：包装坏了
        raise FileNotFoundError(f"{p} 不存在，试试重装 objoke")
    return p


# 兼容别名
path = get


def show(name, encoding="utf-8-sig"):
    """返回该奇怪代码的源码文本（exe 这类二进制会报错，请用 get()）"""
    it = _find(name)
    if it["kind"] == "exe":
        raise ValueError(f"{name} 是二进制文件，用 experiments.get({name!r}) 拿路径")
    p = get(name)
    try:
        return p.read_text(encoding=encoding)
    except UnicodeDecodeError:
        return p.read_text(encoding="utf-8", errors="replace")


# 兼容别名
code = show


def weird(as_dict=False):
    """随机抽一个奇怪代码。

    默认返回源码字符串；as_dict=True 返回 {"key","title","kind","desc","code"}。
    抽到 exe 会自动跳过。
    """
    pool = [it for it in _load()["items"] if it["kind"] != "exe"]
    it = random.choice(pool)
    src = show(it["key"])
    if as_dict:
        return {
            "key": it["key"],
            "title": it["title"],
            "kind": it["kind"],
            "desc": it["desc"],
            "code": src,
        }
    return src


# ---------------- 导出 / 运行 ----------------

def save(name, dest_dir=".", rename=None):
    """把文件复制出来，返回新的路径。

    dest_dir 不存在会自动创建；rename 可指定新文件名。
    """
    it = _find(name)
    dest_dir = Path(dest_dir).expanduser().resolve()
    dest_dir.mkdir(parents=True, exist_ok=True)
    target = dest_dir / (rename or it["file"])
    shutil.copyfile(str(it["path"]), str(target))
    return target


def open(name, program=None):  # noqa: A001  （故意覆盖内置名，调用更顺手）
    """用默认程序打开（html -> 浏览器，exe -> 直接运行，py -> python 跑）"""
    it = _find(name)
    kind = it["kind"]
    p = get(name)
    mode = program or _KIND_OPEN.get(kind, "system")

    if mode == "browser":
        webbrowser.open(p.as_uri())
        return p
    if mode == "python":
        subprocess.Popen([sys.executable, str(p)])
        return p
    if mode == "editor":
        # 没有默认编辑器的话，就把源码打到终端
        try:
            if sys.platform.startswith("win"):
                os.startfile(str(p))
            elif sys.platform == "darwin":
                subprocess.Popen(["open", str(p)])
            else:
                subprocess.Popen(["xdg-open", str(p)])
        except Exception:
            print(show(name))
        return p
    # system
    if sys.platform.startswith("win"):
        os.startfile(str(p))
    elif sys.platform == "darwin":
        subprocess.Popen(["open", str(p)])
    else:
        subprocess.Popen(["xdg-open", str(p)])
    return p


def run(name, args=None):
    """真正执行（只支持 py / exe），返回 subprocess.Popen 对象"""
    it = _find(name)
    kind = it["kind"]
    p = get(name)
    args = list(args or [])
    if kind == "py":
        cmd = [sys.executable, str(p)] + args
    elif kind == "exe":
        if not sys.platform.startswith("win"):
            raise RuntimeError("这个 exe 是 Windows 的，当前系统跑不了")
        cmd = [str(p)] + args
    else:
        raise ValueError(f"{name} 是 {kind}，不能直接 run；html 用 experiments.open()，c 请自己编译")
    return subprocess.Popen(cmd)


def _main():
    """命令行入口：python -m objoke.experiments"""
    print("objoke.experiments —— 奇怪代码仓库")
    print(f"  版本 {_load()['version']}   数据目录 {_DATA_DIR}")
    print()
    for key, title, kind in list(verbose=True):
        print(f"  [{kind:5}] {key:15} {title}")
    print()
    print("用法：python -m objoke <key>  查看源码；python -m objoke --list")
