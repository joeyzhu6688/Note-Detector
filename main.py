import numpy as np
import matplotlib.pyplot as plt
import scipy.io.wavfile as wav
import scipy.signal as signal
def detect_note(data, sample_rate):
    # sample_rate = 56000 # has to be 2 times bigger than the maximum frequency of the signal
    # note_duration = 10.0
    # time_values =np.linspace(0, note_duration, int(sample_rate * note_duration),endpoint=False)
    #y(t)=sin(2*pi*f*t + phi) i guess don't rlly need to worry about the phase for now 
    #also don't need amplitude for now bc we're only trying to find out the frequency of the note not how loud the note is
    # temp_frequency = 880 # example frequency in Hz
    # temp_signal = np.sin(2 * np.pi * temp_frequency * time_values)
    if(data.ndim == 2):
        data = np.mean(data, axis=1)
    frequencies = np.fft.rfftfreq(len(data), 1/sample_rate)
    fft_values = np.fft.rfft(data)
    probable_frequency = frequencies[np.argmax(np.abs(fft_values))] # get the frequency with the highest amplitude in the FFT
    # A440 as the midpoint where you linearlize the frequency you get to determine the note
    if np.max(np.abs(data)) == 0:
        return None, None
    note_number = 69 + 12 * np.log2(probable_frequency / 440) # convert frequency to note number relative to A440
    note_octave = int(note_number // 12)-1
    note_name = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"][int(round(note_number)) % 12]
    # print(f"Note name: {note_name} {note_octave}")
    return note_name, note_octave
def load_wav(file_path):
    sample_rate, data = wav.read(file_path)
    return data, sample_rate
def main():
    file_path = "piano_A4_strong_harmonics.wav"
    data, sample_rate = load_wav(file_path)
    note_name, note_octave = detect_note(data, sample_rate)
    if note_name == None:
        print("No note detected.")
    else:
        print(f"Detected note: {note_name} {note_octave}")

if __name__ == "__main__":
    main()