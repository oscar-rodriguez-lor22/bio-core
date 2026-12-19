#include <filesystem>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>

std::string GetGUPVencorLinux(const std::string& hex_id);
std::vector<std::string> GetGPUVendorsLinux(const std::string);
std::vector<std::string> GetGPUVendorsLinux(const std::filesystem::path filepath);

std::string GetDrmPath() {
    
    return drm_path
}

std::string GetGPUVendorLinux(const std::string& hex_id) {
    /*
        Given a direct rendering manager (GPU device list)
        path, this function will return each GPU's hardware 
        vendor.
    */
    if (hex_id == "0x10de") return "NVIDIA";
    if (hex_id == "0x1002") return "AMD";
    if (hex_id == "0x8086") return "Intel";
    return "Unknown (" + hex_id + ")";
}

std::vector<std::string> GetGPUVendorsLinux(std::string filepath) {
    try {

    } catch () {

    }
}

std::vector<std::string> GetPGUVencorsLinux(const std::filesystem::path drmpath) {
    std::vector<std::string> gpus;

    if (!std::filesystem::exists(drm_path)){std::cerr << "Error: filepath " << filepath.lexically_normal() << " does not exist!"; exit(-1);}


    return gpus
}