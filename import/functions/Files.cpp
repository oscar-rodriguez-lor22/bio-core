/*
Helper functions for working with files. These include
extension checkers, , etc.
*/
#include <array>
#include <string>
#include <filesystem>
#include <iostream>
#include <stdexcept>
#include <typeinfo>

bool IsFileFasta(std::string filepath);
bool IsFileFasta(std::filesystem::path filepath);

bool IsFileFasta(std::string filepath) {
    try { 
        bool res = IsFasta(static_cast<std::filesystem::path>(filepath));
        return res; 
    } catch (const std::exception& e) {
        std::cerr << "Error originating from IsFasta(std::string): " << e.what();
    }
    return false;
}

bool IsFileFasta(std::filesystem::path filepath) {
    std::array<std::string, 4> fasta_extensions = {".fasta", ".fa", ".fna", ".fas"};
    if (!std::filesystem::exists(filepath)) {
        std::cerr << "Error origination from IsFasta(std::filesystem::path): provided path " << filepath.lexically_normal() << " does not exist" << std::endl;
        return false;
    }

    std::string file_extension = filepath.extension();
    for (const auto& extension : fasta_extensions) {
        if (file_extension == extension) { return true; }
    }
    return false;
}

int main(){
    std::string p = "/home/oscar/Dev/GitHub/bio-core/data/fasta/test1.fas";
    return 0;
}