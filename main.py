import numpy as np
import matplotlib.pyplot as plt

fs=2000
t=np.arange(fs)/fs
x1=np.sin(2*np.pi*100*t)
x2=np.sin(2*np.pi*300*t)
x3=np.sin(2*np.pi*400*t)
x=x1+x2+x3
noise=.5*np.random.randn(len(t))
x_noisy=x+noise
X=np.fft.rfft(x_noisy)
freqs=np.fft.rfftfreq(len(x_noisy),1/fs)

plt.figure(figsize=(10,6))
plt.subplot(2,1,1)
plt.plot(t,x_noisy)
plt.xlabel("Time(s)")
plt.ylabel("Amplitude")
plt.title("Noisy signal (time domain)")
plt.xlim(0,0.05)
plt.grid()

plt.subplot(2,1,2)
plt.plot(freqs,np.abs(X))
plt.xlabel("Frequency(Hz)")

plt.title("Frequency Spectrum")

plt.grid()

plt.tight_layout()
plt.show()
