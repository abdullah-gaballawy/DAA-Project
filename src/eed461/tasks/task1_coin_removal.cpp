#include <iostream>
#include <vector>
#include <string>
#include <utility>
using namespace std;

// Returns whether all coins can be removed and their removal order.
pair<bool, vector<int> > removeCoins(int n, vector<char> coins) {
    vector<int> order;
    int heads = 0;

    // Count the Heads coins.
    for (int i = 0; i < n; i++) {
        if (coins[i] == 'H') {
            heads++;
        }
    }

    // If the number of Heads is even, removal is impossible.
    if (heads % 2 == 0) {
        return make_pair(false, order);
    }

    int left = 0;

    while (left < n) {
        // Find the first Heads coin from the left.
        int j = left;
        while (j < n && coins[j] != 'H') {
            j++;
        }

        // Remove this coin and the coins before it, from right to left.
        for (int i = j; i >= left; i--) {
            order.push_back(i);
            coins[i] = 'X'; // X means that the coin was removed.

            // Flip the left neighbor if it has not been removed.
            if (i > 0 && coins[i - 1] != 'X') {
                if (coins[i - 1] == 'H') coins[i - 1] = 'T';
                else coins[i - 1] = 'H';
            }

            // Flip the right neighbor if it has not been removed.
            if (i + 1 < n && coins[i + 1] != 'X') {
                if (coins[i + 1] == 'H') coins[i + 1] = 'T';
                else coins[i + 1] = 'H';
            }
        }

        left = j + 1;
    }

    return make_pair(true, order);
}

int main() {
    int n;
    string row;

    cout << "Enter n and the coins (H/T): ";
    cin >> n >> row;

    if (n < 1 || n != (int)row.size()) {
        cout << "Invalid input.\n";
        return 0;
    }

    for (int i = 0; i < n; i++) {
        if (row[i] != 'H' && row[i] != 'T') {
            cout << "Use only H and T.\n";
            return 0;
        }
    }

    vector<char> coins(row.begin(), row.end());
    pair<bool, vector<int> > answer = removeCoins(n, coins);

    if (answer.first == false) {
        cout << "Possible: No\n";
    } else {
        cout << "Possible: Yes\n";
        cout << "Removal order: ";

        for (int i = 0; i < (int)answer.second.size(); i++) {
            cout << answer.second[i];
            if (i != (int)answer.second.size() - 1) {
                cout << " ";
            }
        }
        cout << "\n";
    }

    return 0;
}
