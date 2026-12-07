#include <iostream>

int arr[100][100];
int answer = 0;

int main() {
    for(int i = 0; i < 4; i++) {
        int a, b, c, d;
        std :: cin >> a >> b >> c >> d;

        //해당 영역만큼 1로 변환
        for(int i = a; i < c; i++) {
            for(int j = b; j < d; j++) {
                arr[i][j] = 1;
            }
        }
    }

    //완전탐색
    for(int i = 0; i < 100; i++) {
        for(int j = 0; j < 100; j++) {
            if(arr[i][j] == 1) answer += 1;
        }
    }
    std :: cout << answer;
}
