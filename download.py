#!/usr/bin/env python3
"""Download and verify the official DirectorStudio 1.8 ZIP. Requires Python 3.9+."""
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from http.client import HTTPException
import hashlib, os, socket, sys, time

BASE = 'https://github.com/wybwyb24/DirectorStudio/releases/download/v1.8/'
PARTS = (
    ('DirectorStudio-v1.8-full.zip.001', 1610612736, '6092f55e033d492797919f42252f5928b30502be0c54f59dac36bfbe72df84ca'),
    ('DirectorStudio-v1.8-full.zip.002', 1461400774, '21807bc9b6bb45bcafbe6b61c0bb98ebea9bc6ad53a644760e4677ed0f787341'),
)
OUTPUT = '取景-摄影工作台-v1.8-分享版.zip'
SHA256 = '11e1722b15e225aafa9d934c9292cdce6d9c46f46aeb030d86645422c95b429b'
TOTAL = sum(p[1] for p in PARTS)
CHUNK = 1024 * 1024


def read_hash(f, count):
    h = hashlib.sha256()
    while count:
        block = f.read(min(CHUNK, count))
        if not block:
            raise RuntimeError('本地文件不完整，请检查磁盘空间，并重新打开下载器。')
        count -= len(block)
        h.update(block)
    return h


def get_part(f, start, part):
    name, size, signature = part
    number = name.rsplit('.', 1)[-1]
    for attempt in range(5):
        f.seek(0, 2)
        pos = min(size, f.tell() - start)
        if pos < 0:
            raise RuntimeError('上一个分卷不完整。请保留下载文件并重新打开。')
        f.seek(start)
        h = read_hash(f, pos)
        if pos < size:
            headers = {'User-Agent': 'DirectorStudio-Downloader/1.8', 'Accept-Encoding': 'identity'}
            if pos:
                headers['Range'] = 'bytes=%d-' % pos
            try:
                with urlopen(Request(BASE + name, headers=headers), timeout=60) as response:
                    if not response.geturl().startswith('https://'):
                        raise RuntimeError('下载地址异常，已停止。请从 GitHub 发布页重新下载。')
                    if response.status == 206:
                        required = 'bytes %d-%d/%d' % (pos, size - 1, size)
                        if response.headers.get('Content-Range') != required:
                            raise RuntimeError('服务器返回了不同的分卷范围。请稍后重试。')
                    elif response.status == 200:
                        if pos:
                            print('服务器未提供续传，从本分卷开头重新接收。')
                            f.seek(start)
                            pos, h = 0, hashlib.sha256()
                    else:
                        raise RuntimeError('服务器未返回分卷，请稍后重试。')
                    expected = response.headers.get('Content-Length')
                    if expected is not None and expected != str(size - pos):
                        raise RuntimeError('下载大小与发布清单不符。请检查网络后重新打开。')
                    last = 0
                    while pos < size:
                        block = response.read(min(CHUNK, size - pos))
                        if not block:
                            raise ConnectionError('连接提前断开')
                        f.write(block)
                        h.update(block)
                        pos += len(block)
                        if time.monotonic() - last >= 0.6 or pos == size:
                            print('\r分卷 %s　总体进度 %5.1f%%　%.2f / %.2f GB' % (
                                number, (start + pos) * 100 / TOTAL, (start + pos) / 1e9, TOTAL / 1e9),
                                end='', flush=True)
                            last = time.monotonic()
                    print()
            except HTTPError as exc:
                if exc.code in (401, 403, 404):
                    raise RuntimeError('GitHub 暂时无法提供分卷 %s（HTTP %d）。请检查发布页的访问权限。' % (number, exc.code)) from None
                print('\nGitHub 返回 HTTP %d，稍后重试。' % exc.code)
                time.sleep(2 + attempt)
                continue
            except (URLError, HTTPException, TimeoutError, ConnectionError, socket.timeout):
                print('\n网络中断，正在尝试续传（%d/5）。' % (attempt + 1))
                time.sleep(2 + attempt)
                continue
        if h.hexdigest() == signature:
            print('分卷 %s 已校验。' % number)
            return
        # Only reset this downloader's own partial ZIP, never an existing finished ZIP.
        f.truncate(start)
        print('分卷 %s 校验不通过，重新下载这一卷。' % number)
    raise RuntimeError('暂时未能下载分卷 %s。进度已保留，请稍后重新打开下载器。' % number)


def download(folder):
    out = folder / OUTPUT
    if out.is_symlink():
        raise RuntimeError('目标文件是链接，请在新的文件夹内重试。')
    if out.exists():
        if out.is_file() and out.stat().st_size == TOTAL:
            with out.open('rb') as f:
                if read_hash(f, TOTAL).hexdigest() == SHA256:
                    print('完整版已下载并通过校验，跳过下载。')
                    return out
        raise RuntimeError('已有同名文件，已保留。请先将其移到别处。')
    partial = folder / '.DirectorStudio-v1.8-11e1722b15e2.partial'
    if partial.is_symlink() or (partial.exists() and not partial.is_file()):
        raise RuntimeError('临时文件异常，请在新的文件夹内重试。')
    with os.fdopen(os.open(partial, os.O_CREAT | os.O_RDWR | getattr(os,'O_NOFOLLOW',0),0o600),'r+b') as f:
        if os.fstat(f.fileno()).st_nlink != 1 or os.fstat(f.fileno()).st_size > TOTAL:
            raise RuntimeError('临时文件异常，请换一个文件夹重试。')
        if os.name == 'posix':
            import fcntl
            try:
                fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                raise RuntimeError('已有一个下载窗口正在运行。') from None
        start = 0
        for part in PARTS:
            get_part(f, start, part)
            start += part[1]
        f.flush()
        os.fsync(f.fileno())
        print('正在核对完整 ZIP…')
        f.seek(0)
        if read_hash(f, TOTAL).hexdigest() != SHA256 or f.read(1):
            raise RuntimeError('完整校验不通过，未生成 ZIP。请重新下载。')
        # Never replace an existing file if another download has just finished.
        os.link(partial,out)
        partial.unlink()
    return out


if __name__ == '__main__':
    print('取景 1.8 · Mac 摄影工作台\n从 GitHub 下载 3.07 GB，下载与解压建议预留 7 GB。')
    try:
        saved = download(Path(__file__).resolve().parent)
    except KeyboardInterrupt:
        sys.exit('\n已暂停，重新打开可续传。')
    except (RuntimeError,OSError) as exc:
        sys.exit('\n未完成下载。%s\n可按 README.md 的分卷方式下载。' % exc)
    print('校验完成。请双击下面的文件解压，再双击「打开摄影工作台.command」。\n%s' % saved)

