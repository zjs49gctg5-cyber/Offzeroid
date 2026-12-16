"""Local Applio launcher for offzeroid_singer."""
import os
import sys
import shutil
import subprocess
from pathlib import Path
from datetime import datetime

tool = Path(__file__).resolve().parent
base = tool.parent
app = Path(sys.executable).parent
if app.name.lower() in ("bin", "scripts"):
    app = app.parent
app = app.parent
os.environ.update(OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1",
                  VECLIB_MAXIMUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1",
                  PYTORCH_ENABLE_MPS_FALLBACK="1")
if os.name == "nt":
    os.environ["PATH"] = os.pathsep.join([str(Path(sys.executable).parent / "Library/bin"),
                                          str(app), os.environ.get("PATH","")])

def run():
    import soundfile as sf
    import numpy as np
    from scipy.signal import resample_poly
    from math import gcd
    for path in [app/"rvc/infer/infer.py", app/"rvc/models/predictors/rmvpe.pt",
                 app/"rvc/models/embedders/contentvec/config.json",
                 app/"rvc/models/embedders/contentvec/pytorch_model.bin",
                 base/"offzeroid_singer.pth", base/"offzeroid_singer.index"]:
        if not path.is_file():
            sys.exit(f"必要なファイルがありません。README.md を確認してください。\n{path}")
    values = sys.argv[1:]
    path = values[0] if values else input("ボーカル音源のパスを入力して Enter > ")
    src = Path(path.strip().strip('"')).expanduser().resolve()
    if not src.is_file():
        sys.exit(f"入力ファイルが見つかりません。{src}")
    def ask(n, label, default, lo, hi, kind=float):
        while True:
            raw = (values[n] if n < len(values) else default) if len(values)>1 else input(
                f"{label}（{lo}〜{hi}）[{default}] > ").strip()
            try:
                val = kind(raw or default)
                if lo <= val <= hi:
                    return str(val)
            except ValueError:
                pass
            if len(values)>1:
                sys.exit("設定値が範囲外です。")
            print("範囲内の半角数字を入力してください。")
    pitch = ask(1,"移調する半音数",-12,-24,24,int)
    os.environ["STYLE"] = ask(2,"崩し方",0.45,0,1.5)
    os.environ["PRON"] = ask(3,"サ行・シ音",0.7,0,1)
    os.environ["BREATH"] = ask(4,"息継ぎの音量",0.65,0,1.5)
    out = base/"output"/(src.stem[:48]+datetime.now().strftime("_%Y%m%d_%H%M%S_%f"))
    out.mkdir(parents=True)
    wav = out/"input.wav"
    try:
        x,s = sf.read(src,always_2d=True,dtype="float32")
    except sf.LibsndfileError:
        if not shutil.which("ffmpeg"):
            sys.exit("入力を読み込めません。PCM WAVに変換してお試しください。")
        subprocess.run(["ffmpeg","-nostdin","-loglevel","error","-i",src,"-vn","-ar","44100",
                        "-ac","1","-c:a","pcm_s24le",wav],check=True)
    else:
        x = x.mean(axis=1)
        if len(x)<s//2 or not np.isfinite(x).all() or np.max(np.abs(x))<1e-6:
            sys.exit("0.5秒以上の歌声が入った音源を選んでください。")
        g = gcd(s,44100)
        sf.write(wav,resample_poly(x,44100//g,s//g),44100,"PCM_24")
    mid = out/"pitch.wav"
    final = out/"Original.wav"
    subprocess.run([sys.executable, tool/"style.py","--input-path",wav,"--output-path",mid,
        "--pth-path",base/"offzeroid_singer.pth","--index-path",base/"offzeroid_singer.index",
        "--index-rate","0.2","--pitch",pitch,"--f0-method","rmvpe","--protect","0.25",
        "--volume-envelope","0.15"],cwd=app,check=True)
    subprocess.run([sys.executable,tool/"timing.py",mid,final],cwd=app,check=True)
    print("保存先",final)
if __name__=="__main__":
    run()
