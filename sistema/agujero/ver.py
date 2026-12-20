import sherpa_onnx as S,soundfile as sf,glob,subprocess
subprocess.run('ffmpeg -v error -y -i "Que pasa si caes en un agujero negro.mp4" -ar 16000 -ac 1 v.wav',shell=True)
g=glob.glob('/home/claude/m/sherpa*/')[0];q=lambda p:glob.glob(g+p)[0]
r=S.OfflineRecognizer.from_whisper(encoder=q('*encoder*'),decoder=q('*decoder*'),tokens=q('*tokens.txt'),language='es',task='transcribe',num_threads=2)
x,sr=sf.read('v.wav',dtype='float32')
for a in range(0,61,10): z=r.create_stream();z.accept_waveform(sr,x[a*sr:(a+10)*sr]);r.decode_stream(z);print(a,z.result.text)
