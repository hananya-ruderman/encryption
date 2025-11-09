from core.encryption import encrypt, decrypt
def get_message_and_encrypt():
    message  = input("write your message: ")

    with open('secret.txt','w')as secret_file:
       secret_file.write(encrypt(message.upper()))

def get_file_centent(file):
      with open(file,'r')as file:
        return file.read()


def get_encrypted_message_decrypt():
  
    with open('non_secret.txt','w')as non_secret_file:
        non_secret_file.write(decrypt(get_file_centent('secret.txt')))
    
