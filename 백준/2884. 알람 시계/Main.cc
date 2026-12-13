#include <iostream>
using namespace std;

int main() {
    int hour = 0;
    int min = 0;

    cin >> hour >> min;

    if(min - 45 < 0) {
        hour -= 1;
        min = 60 + min - 45;
    }
    else {
        min -= 45;
    }

    if(hour < 0) {
        hour = 23;
    }

    cout << hour << " " << min;


}