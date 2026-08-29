#include <iostream>
#include <fstream>
#include <vector>
#include <string>
#include <cstring>
using namespace std;

class RC4 {
private:
    unsigned char S[256];
    unsigned char key[256];
    int key_length;
    
public:
    RC4(const unsigned char* k, int len) {
        key_length = len;
        memcpy(key, k, len);
        init();
    }
    
    void init() {
        for (int i = 0; i < 256; i++) {
            S[i] = i;
        }
        int j = 0;
        for (int i = 0; i < 256; i++) {
            j = (j + S[i] + key[i % key_length]) % 256;
            unsigned char temp = S[i];
            S[i] = S[j];
            S[j] = temp;
        }
    }
    
    void crypt(unsigned char* data, int len) {
        int i = 0, j = 0;
        for (int k = 0; k < len; k++) {
            i = (i + 1) % 256;
            j = (j + S[i]) % 256;
            unsigned char temp = S[i];
            S[i] = S[j];
            S[j] = temp;
            unsigned char keystream = S[(S[i] + S[j]) % 256];
            data[k] ^= keystream;
        }
    }
};

int main() {
    const unsigned char key[] = "CTC-229-26";
    int keylen = strlen((const char*)key);
    
    fstream file("file.txt", ios::binary | ios::in | ios::out);
    if (!file) {
        cerr << "Error opening file.txt" << endl;
        return 1;
    }
    
    file.seekg(0, ios::end);
    streamsize size = file.tellg();
    file.seekg(0, ios::beg);
    
    vector<unsigned char> buffer(size);
    if (!file.read(reinterpret_cast<char*>(buffer.data()), size)) {
        cerr << "Error reading file" << endl;
        return 1;
    }
    
    RC4 rc4(key, keylen);
    rc4.crypt(buffer.data(), size);
    
    file.seekp(0, ios::beg);
    if (!file.write(reinterpret_cast<char*>(buffer.data()), size)) {
        cerr << "Error writing file" << endl;
        return 1;
    }
    
    cout << "Decryption complete! file.txt is restored to original." << endl;
    return 0;
}
