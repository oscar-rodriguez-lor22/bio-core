/*
 * Nuclotide substitution matrices are designed as CDF's to make
 * substitution logic use unifrom random distributions instead of 
 * more complex distributions. Example:
 * ```
 * 	inline uint8_t mutate_base(uint8_t base_idx, double u) {
 *   		// u is uniform random in [0.0, 1.0)
 *   		if (u < K80_CDF[base_idx][0]) return 0;
 *   		if (u < K80_CDF[base_idx][1]) return 1;
 *   		if (u < K80_CDF[base_idx][2]) return 2;
 *   		return 3;
 *	}
 * ```
 */

constexpr double K80_CDF[4][4] = {
	//     A       C       G       T
    	{ 0.0000, 0.2500, 0.7500, 1.0000 }, // A
    	{ 0.2500, 0.2500, 0.5000, 1.0000 }, // C
    	{ 0.5000, 0.7500, 0.7500, 1.0000 }, // G
    	{ 0.2500, 0.7500, 1.0000, 1.0000 }  // T
};

// High transition rate, use for PacBio substitutions
constexpr double K80_HIGH_TI[4][4] = {
    	//     A       C       G       T
    	{ 0.0000, 0.0833, 0.8334, 0.0833 }, // A
    	{ 0.0833, 0.0000, 0.0833, 0.8334 }, // C
    	{ 0.8334, 0.0833, 0.0000, 0.0833 }, // G
    	{ 0.0833, 0.8334, 0.0833, 0.0000 }  // T
};

constexpr double JC69_CDF[4][4] = {
	//     A       C       G       T
    	{ 0.0000, 0.3333, 0.6667, 1.0000 }, // A 
    	{ 0.3333, 0.3333, 0.6667, 1.0000 }, // C 
    	{ 0.3333, 0.6667, 0.6667, 1.0000 }, // G 
    	{ 0.3333, 0.6667, 1.0000, 1.0000 }  // T 
};

constexpr double ILLUMINA_ERROR[4][4] = {
    	//     A       C       G       T
    	{ 0.0000, 0.4800, 0.2700, 0.2500 }, // A 
    	{ 0.4200, 0.0000, 0.1900, 0.3900 }, // C 
    	{ 0.3600, 0.1700, 0.0000, 0.4700 }, // G 
    	{ 0.2600, 0.3100, 0.4300, 0.0000 }  // T 
};