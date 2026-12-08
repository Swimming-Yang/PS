//
// Created by Swimming on 2026. 12. 8..
//

#include <iostream>

using namespace std;

int main() {
    int N, M;
    cin >> N >> M;

    int vec1[N][M];
    int vec2[N][M];
    int answer[N][M];

    for (int i = 0; i < N * 2; i++) {
        if (i < N) {
            for (int j = 0; j < M; j++) {
                cin >> vec1[i][j];
            }
        }
        
        else {
            for (int j = 0; j < M; j++) {
                cin >> vec2[i - N][j];
            }
        }
    }

    for (int i = 0; i < N; i++) {
        for (int j = 0; j < M; j++) {
            answer[i][j] = vec1[i][j] + vec2[i][j];
            cout << answer[i][j] << " ";
        }
        cout << "\n";
    }

}