#include <iostream>
#include <fstream>
#include <string>
using namespace std;

int main() {
    ofstream file("file.txt");
    if (!file) {
        cerr << "Error creating file.txt" << endl;
        return 1;
    }
    file << "Hi am Tsegazaeb Fikre, am 4th year software engineering student,\n";
    file << "And i attend in INSA 5th cyber talent summer camp and i did have best experience";
    file.close();
    cout << "file.txt created successfully!" << endl;
    return 0;
}
