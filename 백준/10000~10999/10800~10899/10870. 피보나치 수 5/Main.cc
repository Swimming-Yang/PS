#include <iostream>
using namespace std;


int fibo(int num) {
    if(num == 0)
        return 0;

    if(num == 1)
        return 1;

    return fibo(num-2) + fibo(num-1);
}

int main() {
    int target_num;
    cin >> target_num;
    cout << fibo(target_num);
}