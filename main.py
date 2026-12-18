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
    if np.max(np.abs(data)) == 0:
        return None, None
    frequencies = np.fft.rfftfreq(len(data), 1/sample_rate)
    fft_values = np.fft.rfft(data)
    spectrum = np.abs(fft_values)
    peaks = signal.find_peaks(spectrum,prominence=np.max(spectrum) * 0.01,distance=5)[0]
    peak_frequencies = frequencies[peaks]
    peak_magnitudes = spectrum[peaks]
    valid = (peak_frequencies >= 20) & (peak_frequencies <= 5000)
    peak_frequencies = peak_frequencies[valid]
    peak_magnitudes = peak_magnitudes[valid]
    best_frequency = None
    best_score = 0

    for candidate in peak_frequencies:
        score = 0

        for frequency in peak_frequencies:
            ratio = frequency / candidate

            if ratio >= 1 and abs(ratio - round(ratio)) < 0.03:
                score += 1

        if score > best_score:
            best_score = score
            best_frequency = candidate
    if best_frequency is None:
            return None, None

    # A440 as the midpoint where you linearlize the frequency you get to determine the note
    
    note_number = 69 + 12 * np.log2(best_frequency / 440) # convert frequency to note number relative to A440
    note_octave = int(note_number // 12)-1
    note_name = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"][int(round(note_number)) % 12]
    return note_name, note_octave
def load_wav(file_path):
    sample_rate, data = wav.read(file_path)
    return data, sample_rate
def main():
    file_path = "piano_Dsharp7.wav"
    data, sample_rate = load_wav(file_path)
    note_name, note_octave = detect_note(data, sample_rate)
    if note_name == None:
        print("No note detected.")
    else:
        print(f"Detected note: {note_name} {note_octave}")

if __name__ == "__main__":
    main()