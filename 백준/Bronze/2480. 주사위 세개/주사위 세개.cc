//
// Created by Swimming on 2026. 12. 12..
//
#include <iostream>
#include <algorithm>

using namespace std;

int two(int a, int b) {
    return 1000 + (a * 100);
}

int main() {
    int a, b, c;
    cin >> a >> b >> c;
    int answer;

    if (a == b && b == c && a == c) {
        answer = 10000 + (a * 1000);
    }

    else if (a == b && b != c) {
        answer = two(a, b);
    }
    else if (a == c && b != a) {
        answer = two(a, c);
    }
    else if (b == c && a != c) {
        answer = two(b, c);
    }

    else if (a != b && b != c && c != a) {
        answer = std::max({a, b, c}) * 100;
    }

    cout << answer;

}