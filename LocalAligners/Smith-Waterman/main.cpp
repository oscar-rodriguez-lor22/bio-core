#include <cstdlib>
#include <cstdio>
#include <mpi.h>
#include <sys/time.h>

unsigned char* GPU_Init(const int size);
void GPU_Exec();
void GPU_Fini();

int main (int argc, char* argv []){
    // Argument checking
    if (argc != 3) {fprintf(stderr, "USAGE: %s use_gpu sequence_file1 sequence_file2\n", argv[0]); exit(-1);}
    
    const int use_gpu = atoi(argv[1]);
    if (use_gpu != 0 && use_gpu != 1) {fprintf(stderr, "ERROR: use_gpu must be 0 or 1\n"); exit(-1);}
    
    const char* seq_file1 = argv[2];
    if (seq_file1 == NULL) {fprintf(stderr, "ERROR: sequence_file1 must be provided\n"); exit(-1);}

    const char* seq_file2 = argv[3];
    if (seq_file2 == NULL) {fprintf(stderr, "ERROR: sequence_file2 must be provided\n"); exit(-1);}

    // Work distribution 

    // Memory allocation
    int sequence1_length;
    int sequence2_length;
    unsigned char* scoring_matrix = new unsigned char[sequence1_length * sequence2_length]; 
    unsigned char* d_scoring_matrix = GPU_Init(sequence1_length * sequence2_length);

    // Start timing + Smith-Waterman execution
    timeval beg, end;
    gettimeofday(&beg, NULL);

    if (use_gpu) { GPU_SmithWaterman(); } 
    else { CPU_SmithWaterman(); }

    // End timing
    gettimeofday(&end, NULL);

    // Copy GPU results back to CPU memory
    if (use_gpu) {cudaMemcpy(scoring_matrix, d_scoring_matrix, sequence1_length * sequence2_length, cudaMemcpyDeviceToHost);}

    // Output results
    const double runtime = (end.tv_sec - beg.tv_sec) + (end.tv_usec - beg.tv_usec) / 1000000.0;
    printf("Runtime: %f seconds\n", runtime);
    return 0;
}
// Make HIP (AMD) equivalent of CUDA functions, check manufacturer and call appropriate functions. -