#include <algorithm>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>

struct Slot {
    int day;
    int start_min;
    int end_min;
};

struct Section {
    int id;
    int course_idx;
    std::string label;
    std::vector<Slot> slots;
};

static bool slots_overlap(const Slot& a, const Slot& b) {
    return a.day == b.day && a.start_min < b.end_min && b.start_min < a.end_min;
}

static bool sections_clash(const Section& a, const Section& b) {
    for (const auto& sa : a.slots) {
        for (const auto& sb : b.slots) {
            if (slots_overlap(sa, sb)) return true;
        }
    }
    return false;
}

// Input format:
//   num_courses max_results
//   For each course:
//     num_sections
//     For each section:
//       label num_slots d1 s1 e1 d2 s2 e2 ...
int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int num_courses = 0, max_results = 100;
    if (!(std::cin >> num_courses >> max_results)) return 0;

    std::vector<Section> all_sections;
    std::vector<std::vector<int>> course_secs(num_courses);

    for (int c = 0; c < num_courses; ++c) {
        int m = 0;
        std::cin >> m;
        for (int j = 0; j < m; ++j) {
            Section s;
            s.id = (int)all_sections.size();
            s.course_idx = c;
            int k = 0;
            std::cin >> s.label >> k;
            s.slots.resize(k);
            for (int t = 0; t < k; ++t) {
                std::cin >> s.slots[t].day >> s.slots[t].start_min >> s.slots[t].end_min;
            }
            course_secs[c].push_back(s.id);
            all_sections.push_back(std::move(s));
        }
    }

    int total_secs = static_cast<int>(all_sections.size());
    std::vector<std::vector<char>> clash(total_secs, std::vector<char>(total_secs, 0));
    for (int i = 0; i < total_secs; ++i) {
        for (int j = i + 1; j < total_secs; ++j) {
            if (all_sections[i].course_idx != all_sections[j].course_idx &&
                sections_clash(all_sections[i], all_sections[j])) {
                clash[i][j] = clash[j][i] = 1;
            }
        }
    }

    std::vector<int> order(num_courses);
    std::iota(order.begin(), order.end(), 0);
    std::sort(order.begin(), order.end(), [&](int a, int b) {
        return course_secs[a].size() < course_secs[b].size();
    });

    std::vector<int> chosen;
    chosen.reserve(num_courses);
    int found = 0;

    auto dfs = [&](auto&& self, int depth) -> void {
        if (found >= max_results) return;
        if (depth == num_courses) {
            ++found;
            for (size_t i = 0; i < chosen.size(); ++i) {
                if (i) std::cout << ' ';
                std::cout << all_sections[chosen[i]].label;
            }
            std::cout << '\n';
            return;
        }
        int c = order[depth];
        for (int sid : course_secs[c]) {
            bool ok = true;
            for (int prev : chosen) {
                if (clash[sid][prev]) {
                    ok = false;
                    break;
                }
            }
            if (!ok) continue;
            chosen.push_back(sid);
            self(self, depth + 1);
            chosen.pop_back();
        }
    };

    dfs(dfs, 0);
    std::cout << "COUNT " << found << "\n";
    return 0;
}
