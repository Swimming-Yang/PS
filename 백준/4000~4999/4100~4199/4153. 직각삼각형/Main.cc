#include <iostream>
#include <algorithm>
using namespace std;

int main() {
    while(true) {
        int a, b, c;
        cin >> a >> b >> c;

        if(a == 0 && b == 0 && c == 0) {
            break;
        }

        else{
            int max_num = max(a, max(b, c));
            if(max_num == a) {
                if(a * a == (b * b) + (c * c)) cout << "right" << "\n";
                else cout << "wrong" << "\n";
            }

            else if(max_num == b) {
                if(b * b == (a * a) + (c * c)) cout << "right" << "\n";
                else cout << "wrong" << "\n";
            }

            else if(max_num == c) {
                if(c * c == (b * b) + (a * a)) cout << "right" << "\n";
                else cout << "wrong" << "\n";
            }
        }
    }
}