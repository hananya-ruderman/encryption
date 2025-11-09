from core.io_file import get_message_and_encrypt, get_file_centent, get_encrypted_message_decrypt


if __name__ == '__main__':
    get_message_and_encrypt()
    print(get_file_centent('secret.txt'))
    get_encrypted_message_decrypt()
    print(get_file_centent('non_secret.txt'))

