#include <iostream>

static int arr[1000];
static int cur_loc = 0;

int add(int a, int b) {
    int answer = 0;

    for(int i = a - 1; i < b; i++) {
        answer += arr[i];
    }

    return answer;
}

int main() {
    int a, b;
    std::cin >> a >> b;

    // 배열 채우기
    for(int i = 1; i <= 1000; i++) {
        for(int j = 1; j <= i; j++) {

            arr[cur_loc] = i;
            cur_loc++;

            if(cur_loc == 1000) {
                break;
            }
        }

        if(cur_loc == 1000) {
            break;
        }
    }

    // 합 구하는 함수로 이동
    int answer = add(a, b);

    // 정답 출력
    std::cout << answer;

    return 0;
}