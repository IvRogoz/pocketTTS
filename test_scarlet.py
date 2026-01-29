import subprocess
import sys

TEXT = "This is my cloned scarlet voice speaking now. Fuck yeah it works!"
VOICE_FILE = r".\scarlet_voice.safetensors"          
OUTPUT_FILE = "scarlet_output.wav"                   
TEMPERATURE = 0.7                                    # optional: lower = more monotone, higher = more variation

def main():
    print("Starting Pocket TTS generation with Scarlet voice...")
    print(f"Text:     {TEXT}")
    print(f"Voice:    {VOICE_FILE}")
    print(f"Output:   {OUTPUT_FILE}")
    print(f"Temp:     {TEMPERATURE}\n")

    cmd = [
        "pocket-tts", "generate",
        "--text", TEXT,
        "--voice", VOICE_FILE,
        "--output-path", OUTPUT_FILE,  
        "--temperature", str(TEMPERATURE),
        # "--device", "cpu",            # uncomment if you need to force CPU
    ]

    try:
        print("Running command → " + " ".join(cmd))
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        
        if result.stdout.strip():
            print("\nOutput from pocket-tts:\n" + result.stdout)
        if result.stderr.strip():
            print("\nWarnings/Errors:\n" + result.stderr, file=sys.stderr)
        
        print(f"\nDone! Check the file: {OUTPUT_FILE}")
        
    except FileNotFoundError:
        print("Error: 'pocket-tts' not found. Make sure it's installed and in your PATH.", file=sys.stderr)
        sys.exit(1)
    except subprocess.CalledProcessError as e:
        print(f"Failed (exit code {e.returncode})", file=sys.stderr)
        print(e.stderr, file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()