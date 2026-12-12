//
// Created by Swimming on 2026. 12. 12..
//
#include <iostream>
using namespace std;

int main() {
    int a, b, c, d, e;
    cin >> a >> b >> c >> d >> e;
    int aa, bb, cc, dd, ee;
    aa = a * a;
    bb = b * b;
    cc = c * c;
    dd = d * d;
    ee = e * e;

    int answer = (aa + bb + cc + dd + ee) % 10;
    cout << answer;

}