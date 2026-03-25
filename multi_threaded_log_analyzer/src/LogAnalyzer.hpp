#ifndef LOG_ANALYZER_HPP
#define LOG_ANALYZER_HPP

#include <string>
#include <map>
#include <mutex>
#include <vector>
#include "ThreadSafeQueue.hpp"

struct LogStats {
    std::map<std::string, int> levelCounts;
    int totalLogs = 0;
    std::mutex statsMutex;

    void add(const std::string& level) {
        std::lock_guard<std::mutex> lock(statsMutex);
        levelCounts[level]++;
        totalLogs++;
    }
};

class LogAnalyzer {
public:
    static void producer(const std::string& filename, ThreadSafeQueue<std::string>& queue);
    static void consumer(ThreadSafeQueue<std::string>& queue, LogStats& stats);
    static void processLogs(const std::string& filename, int numConsumers);
};

#endif // LOG_ANALYZER_HPP
