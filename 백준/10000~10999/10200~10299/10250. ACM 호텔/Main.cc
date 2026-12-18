#include <iostream>
using namespace std;

int main() {
    int testcase_num;
    cin >> testcase_num;
    for(int i = 0; i < testcase_num; i++){
        int height, width, person;
        cin >> height >> width >> person;

        int floor = person % height;
        if(floor == 0) floor = height;
        int room = (person / height) + 1;
        if(person % height == 0) room = person / height;

        int answer = floor * 100 + room;

        cout << answer << "\n";
    }
}