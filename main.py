"""
main.py
-------
Entry point for the Smart Caesar Cipher project.
"""


from breaker import smart_break

def main():
  
   
    text = input("Encrypted text: ")
    shift, result = smart_break(text)
    print("\nDetected shift:", shift)
    print("Decrypted text:")
    print(result)

  

if __name__ == "__main__":
    main()
