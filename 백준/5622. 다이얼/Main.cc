//
// Created by Swimming on 2026. 12. 26..
//
#include <iostream>
using namespace std;

int main() {
    string word;
    char alpha = '1';
    int dist = 0;

    cin >> word;

    for (int i = 0; i < word.size(); i++) {
        alpha = word[i];

        //알파가 ABC면 +4 인데 ABC는  65, 66, 67
        if (alpha >= 'A' && alpha <= 'C') {
            dist += 3;
        }

        if (alpha >= 'D' && alpha <= 'F') {
            dist += 4;
        }

        if (alpha >= 'G' && alpha <= 'I') {
            dist += 5;
        }

        if (alpha >= 'J' && alpha <= 'L') {
            dist += 6;
        }

        if (alpha >= 'M' && alpha <= 'O') {
            dist += 7;
        }

        if (alpha >= 'P' && alpha <= 'S') {
            dist += 8;
        }

        if (alpha >= 'T' && alpha <= 'V') {
            dist += 9;
        }

        if (alpha >= 'W' && alpha <= 'Z') {
            dist += 10;
        }

    }

    cout << dist;
}