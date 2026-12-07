#include <iostream>

int a, b;

int main() {
    std :: cin >> a;
    std :: cin >> b;
    //x 좌표가 + 인 경우
    if(a > 0) {
        if(b > 0) {
            std :: cout << 1;
        }
        else {
            std :: cout << 4;
        }

    }

    else {
    //x 좌표가 - 인 경우
        if(b > 0) {
            std :: cout << 2;
        }
        else {
            std :: cout << 3;
        }
    }
}
