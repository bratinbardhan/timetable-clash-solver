#include <algorithm>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

struct Slot {
    int day;
    int start_min;
    int end_min;
};

struct Section {
    int course_idx;
    std::string label;
    std::vector<Slot> slots;
};

bool slots_overlap(const Slot& a, const Slot& b) {
    return a.day == b.day && a.start_min < b.end_min && b.start_min < a.end_min;
}

bool sections_clash(const Section& a, const Section& b) {
    for (const auto& sa : a.slots) {
        for (const auto& sb : b.slots) {
            if (slots_overlap(sa, sb)) return true;
        }
    }
    return false;
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    std::cout << "solver ready\n";
    return 0;
}
