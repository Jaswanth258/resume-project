#include "LogAnalyzer.hpp"
#include <fstream>
#include <iostream>
#include <thread>
#include <regex>

void LogAnalyzer::producer(const std::string& filename, ThreadSafeQueue<std::string>& queue) {
    std::ifstream file(filename);
    if (!file.is_open()) {
        std::cerr << "Failed to open file: " << filename << std::endl;
        queue.set_finished();
        return;
    }

    std::string line;
    while (std::getline(file, line)) {
        queue.push(line);
    }
    queue.set_finished();
}

void LogAnalyzer::consumer(ThreadSafeQueue<std::string>& queue, LogStats& stats) {
    std::regex logPattern(R"(\[(INFO|ERROR|DEBUG|WARN)\])");
    while (true) {
        auto line = queue.pop();
        if (!line) break;

        std::smatch match;
        if (std::regex_search(*line, match, logPattern)) {
            stats.add(match[1].str());
        }
    }
}

void LogAnalyzer::processLogs(const std::string& filename, int numConsumers) {
    ThreadSafeQueue<std::string> queue;
    LogStats stats;

    auto start = std::chrono::high_resolution_clock::now();

    std::thread prodThread(producer, filename, std::ref(queue));

    std::vector<std::thread> consumers;
    for (int i = 0; i < numConsumers; ++i) {
        consumers.emplace_back(consumer, std::ref(queue), std::ref(stats));
    }

    prodThread.join();
    for (auto& t : consumers) {
        t.join();
    }

    auto end = std::chrono::high_resolution_clock::now();
    std::chrono::duration<double> diff = end - start;

    std::cout << "--- Log Analysis Results ---" << std::endl;
    std::cout << "Total Logs Processed: " << stats.totalLogs << std::endl;
    for (const auto& [level, count] : stats.levelCounts) {
        std::cout << level << ": " << count << std::endl;
    }
    std::cout << "Time taken: " << diff.count() << " seconds" << std::endl;
    std::cout << "Threads used: " << numConsumers << " consumers + 1 producer" << std::endl;
}
