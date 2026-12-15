#include <iostream>
#include <string>
using namespace std;

int main() {
    string line;
    while (getline(cin, line)) {
        if (line == "#") break;

        int cnt = 0;
        for (char c : line) {
            char l = tolower(c);
            if (l == 'a' || l == 'e' || l == 'i' || l == 'o' || l == 'u') cnt++;
        }
        cout << cnt << '\n';
    }
}