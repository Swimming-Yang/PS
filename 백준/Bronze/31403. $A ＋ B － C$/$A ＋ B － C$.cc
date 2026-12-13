//
// Created by Swimming on 2026. 12. 13..
//
#include <iostream>
using namespace std;

int main() {
    int A;
    int B;
    int C;
    cin >> A;
    cin >> B;
    cin >> C;
    int i_num = A + B - C;
    string s_num = to_string(A) + to_string(B);
    int si_num = stoi(s_num);
    int answer = si_num - C;

    cout << i_num << "\n";
    cout << answer;

}