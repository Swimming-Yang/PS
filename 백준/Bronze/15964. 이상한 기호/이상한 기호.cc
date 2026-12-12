//
// Created by Swimming on 2026. 12. 12..
//
#include <iostream>
using namespace std;
int cal(int num_a, int num_b) {
    int result;
    result = (num_a + num_b) * (num_a - num_b);

    return result;
}

int main() {
    int a, b;
    cin >> a >> b;

    int answer = cal(a, b);
    cout << answer;

}

