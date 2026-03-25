#include "LogAnalyzer.hpp"
#include <iostream>

int main(int argc, char* argv[]) {
    std::string logFile = "data/sample.log";
    int numThreads = 4;

    if (argc > 1) {
        logFile = argv[1];
    }
    if (argc > 2) {
        numThreads = std::stoi(argv[2]);
    }

    std::cout << "Starting Multi-threaded Log Analyzer..." << std::endl;
    LogAnalyzer::processLogs(logFile, numThreads);

    return 0;
}
