//
// Created by Swimming on 2026. 12. 27..
//
#include <iostream>
using namespace std;

int main() {
    int hour;
    int min;
    int time;

    cin >> hour >> min;
    cin >> time;

    //1. 분 더하기
    min += time;

    //1. 시간으로 치환
    if (min >= 60) {
        int over_min = 0;
        over_min = min / 60;
        min = min % 60;
        hour += over_min;
    }
    
    //2. 시간 더하기
    if (hour >= 24) {
        hour -= 24;
    }

    cout << hour << " " << min;
}