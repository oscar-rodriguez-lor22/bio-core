static const int ThreadsPerBlock = 512;

static __global__ void GPU_SmithWaterman(){

}

static void CheckCuda(const int line)
{
  cudaError_t e;
  cudaDeviceSynchronize();
  if (cudaSuccess != (e = cudaGetLastError())) {
    fprintf(stderr, "CUDA error %d on line %d: %s\n", e, line, cudaGetErrorString(e));
    exit(-1);
  }
}

unsigned char* GPU_Init(const int size)
{
  unsigned char* d_arr;
  cudaMalloc((void **)&d_arr, size);
  CheckCuda(__LINE__);
  return d_arr;
}

void GPU_Exec(const int start, const int stop, const int width, unsigned char* d_arr)
{
  const int numThreads = stop - start;
  const int numBlocks = (numThreads + ThreadsPerBlock - 1) / ThreadsPerBlock;
  SmithWaterman<<<numBlocks, ThreadsPerBlock>>>();
  CheckCuda(__LINE__);
}

void GPU_Fini(const int size, unsigned char* const arr, unsigned char* const d_arr)
{
  cudaMemcpy(arr, d_arr, size, cudaMemcpyDeviceToHost);
  CheckCuda(__LINE__);
  cudaFree(d_arr);
  CheckCuda(__LINE__);
}