/*

*/
#include <iostream>
#include <fstream>
#include <vector>
#include <string_view>
#include <cstring>
#include <thread>
#include <mutex>
#include <condition_variable>
#include <queue>

class AsyncFastqWriter {
private:
    std::ofstream file_;
    size_t buffer_capacity_;

    // Double-buffering state
    std::vector<char> active_buffer_; // Buffer being filled with new records
    std::vector<char> flush_buffer_; // Buffer being written to disk by background thread

    // Async thread state
    std::thread writer_thread_;
    std::mutex mutex_;
    std::condition_variable cv_;
    bool has_work_ = false;
    bool stop_requested_ = false;

    void WriterLoop() {
        while (true) {
            std::vector<char> to_write;
            {
                std::unique_lock<std::mutex> lock(mutex_);
                cv_.wait(lock, [this] { return has_work_ || stop_requested_; });

                if (stop_requested_ && !has_work_) {
                    break;
                }

                // Swap flush buffer to local buffer for writing
                to_write.swap(flush_buffer_);
                has_work_ = false;
            }

            // Perform disk write outside the lock
            if (!to_write.empty()) {
                file_.write(to_write.data(), to_write.size());
            }

            // Notify producer that flush buffer is free
            cv_.notify_one();
        }
    }

public:
    AsyncFastqWriter(const std::string& filepath, size_t buffer_capacity_mb = 16)
        : buffer_capacity_(buffer_capacity_mb * 1024 * 1024) 
    {
        file_.open(filepath, std::ios::binary | std::ios::out);
        if (!file_.is_open()) {
            throw std::runtime_error("Failed to open output file: " + filepath);
        }

        active_buffer_.reserve(buffer_capacity_);
        flush_buffer_.reserve(buffer_capacity_);

        // Start background I/O worker
        writer_thread_ = std::thread(&AsyncFastqWriter::WriterLoop, this);
    }

    ~AsyncFastqWriter() {
        Close();
    }

    // Zero-copy append for FASTQ records
    void WriteRecord(std::string_view id, std::string_view seq, std::string_view qual) {
        // Calculate needed size: '@' + id + '\n' + seq + '\n' + '+' + '\n' + qual + '\n'
        size_t record_size = 1 + id.size() + 1 + seq.size() + 3 + qual.size() + 1;

        // If buffer will overflow, flush active buffer to background thread
        if (active_buffer_.size() + record_size > buffer_capacity_) {
            Flush();
        }

        // Direct memory append (No heap allocations)
        size_t offset = active_buffer_.size();
        active_buffer_.resize(offset + record_size);
        char* ptr = active_buffer_.data() + offset;

        *ptr++ = '@';
        std::memcpy(ptr, id.data(), id.size()); ptr += id.size();
        *ptr++ = '\n';
        
        std::memcpy(ptr, seq.data(), seq.size()); ptr += seq.size();
        *ptr++ = '\n';
        *ptr++ = '+';
        *ptr++ = '\n';
        
        std::memcpy(ptr, qual.data(), qual.size()); ptr += qual.size();
        *ptr++ = '\n';
    }

    void Flush() {
        if (active_buffer_.empty()) return;

        std::unique_lock<std::mutex> lock(mutex_);
        cv_.wait(lock, [this] { return !has_work_; });

        // Swap active buffer into flush buffer
        flush_buffer_.swap(active_buffer_);
        active_buffer_.clear();
        active_buffer_.reserve(buffer_capacity_);

        has_work_ = true;
        cv_.notify_one();
    }

    void Close() {
        if (writer_thread_.joinable()) {
            Flush(); // Push remaining active data

            {
                std::lock_guard<std::mutex> lock(mutex_);
                stop_requested_ = true;
            }
            cv_.notify_one();
            writer_thread_.join();
        }

        if (file_.is_open()) {
            file_.close();
        }
    }
};