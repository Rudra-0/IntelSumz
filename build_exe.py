import PyInstaller.__main__
import os
import sys

print("Building PDF Summarizer EXE...")
print("This may take several minutes...")

PyInstaller.__main__.run([
    'main.py',
    '--name=PDF_Summarizer',
    '--onefile',
    '--windowed',
    '--add-data=.pythonlibs/lib/python3.11/site-packages/nltk_data:nltk_data',
    '--hidden-import=nltk',
    '--hidden-import=sumy',
    '--hidden-import=pypdf',
    '--hidden-import=openai',
    '--hidden-import=tkinter',
    '--collect-data=nltk',
    '--collect-data=sumy',
    '--noconfirm',
    '--clean',
])

print("\n" + "="*60)
print("Build complete!")
print("="*60)
print(f"\nYour EXE file is located at: dist/PDF_Summarizer.exe")
print("\nIMPORTANT NOTES:")
print("1. The EXE is standalone and can run on any Windows machine")
print("2. For OFFLINE mode: No internet required")
print("3. For ONLINE mode: Requires internet and OpenAI API key")
print("4. First run may take a few seconds to initialize")
print("\nYou can now distribute dist/PDF_Summarizer.exe to users!")
