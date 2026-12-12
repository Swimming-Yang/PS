//
// Created by Swimming on 2026. 12. 12..
//
#include <iostream>

using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(NULL);

    int T, A, B;
    cin >> T;

    for (int i = 0; i < T; ++i) {
        cin >> A >> B;
        cout << A + B << '\n';
    }

    return 0;
}