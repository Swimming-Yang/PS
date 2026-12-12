//
// Created by Swimming on 2026. 12. 12..
//
#include <iostream>
using namespace std;
long long cal(long long num_a, long long num_b) {
    long long result;
    result = (num_a * num_a) - (num_b * num_b);

    return result;
}

int main() {
    long long a, b;
    cin >> a >> b;

    long long answer = cal(a, b);
    cout << answer;

}

