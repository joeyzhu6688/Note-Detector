# Note-Detector
# Piano Note Detector

A Python-based audio analysis project that detects musical notes from recorded audio using digital signal processing.

## Overview

This project analyzes audio recordings to identify the fundamental frequency of a musical note and convert it into its corresponding note name and octave. It uses the Fast Fourier Transform (FFT) to transform audio signals from the time domain into the frequency domain, allowing significant frequencies and their harmonics to be identified.

Rather than simply selecting the loudest frequency, the program analyzes harmonic patterns to estimate the fundamental frequency, helping it identify notes even when their harmonics are stronger than the original frequency.

## Features

- **Audio Input:** Reads WAV audio files for analysis.
- **Stereo Support:** Converts stereo recordings into mono for processing.
- **Frequency Analysis:** Uses FFT to analyze the frequency components of audio signals.
- **Peak Detection:** Identifies significant frequencies within the audio spectrum.
- **Harmonic Analysis:** Evaluates harmonic patterns to estimate the fundamental frequency.
- **Note Identification:** Converts detected frequencies into musical note names and octaves.

## Current Progress

The detector has been tested with recordings from several instruments, including piano, violin, flute, trumpet, and bass guitar.
Currently, the program focuses on detecting one note at a time from WAV recordings.

## Future Goals

- Improve accuracy across different instruments and recording conditions.
- Detect multiple notes played simultaneously.
- Analyze recordings containing multiple notes over time.
- Develop a system capable of transcribing entire recordings.
- Create a web interface where users can upload recordings and view their detected notes.

## How It Works

1. Load an audio recording.
2. Preprocess the audio data.
3. Apply a Hann window and perform an FFT.
4. Detect significant frequency peaks.
5. Analyze harmonic relationships to estimate the fundamental frequency.
6. Convert the frequency into a musical note and octave.

*This project is a template for future projects*
