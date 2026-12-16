#include <iostream>
#include <string>
using namespace std;

int main() {
    char arr[10] = {'0', '1', '2', '3', '4', '5', '6', '7', '8', '9'};
    int answer[10] = {0, 0, 0, 0, 0, 0, 0, 0, 0, 0};
    int a, b, c;
    cin >> a;
    cin >> b;
    cin >> c;

    int total = a * b * c;
    string total_s = std::to_string(total);

    for(int i = 0; i < total_s.size(); i++) {
        char cur_alpha = total_s[i];

        for(int j = 0; j < 10; j++) {
            if(cur_alpha == arr[j]) answer[j] += 1;
        }
    }

    for(int i = 0; i < 10; i++) {
        cout << answer[i] << "\n";
    }
}