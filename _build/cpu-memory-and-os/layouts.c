/* Struct-layout claims used in the book, checked with sizeof/offsetof (gcc, x86-64 SysV ABI).
   C# blittable structs with LayoutKind.Sequential and default packing follow the same natural-alignment rule. */
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>

#define CHECK(expr, what) printf("%s %s\n", (expr) ? "OK  " : "FAIL", what)

struct ByteIntByte { uint8_t a; int32_t b; uint8_t c; };                 /* s13 sizeof-byte-int-byte */
struct ShortDoubleInt { int16_t a; double b; int32_t c; };               /* s13 offset-of-field */
struct Wasteful { uint8_t A; int64_t B; uint8_t C; int32_t D; int16_t E; };  /* s13 reorder-saves, worked example */
struct Compact { int64_t B; int32_t D; int16_t E; uint8_t A; uint8_t C; };
#pragma pack(push, 1)
struct WastefulPacked { uint8_t A; int64_t B; uint8_t C; int32_t D; int16_t E; };
struct FlagTimestampPacked { uint8_t Flag; int64_t Timestamp; };         /* s13 pack-one-tradeoff */
#pragma pack(pop)
struct LongByte { int64_t a; uint8_t b; };                                /* s13 array-stride */
struct FlagTimestamp { uint8_t Flag; int64_t Timestamp; };
struct Particle { float X, Y, Z, VX, VY, VZ, Mass; int32_t Id; };         /* s8 */
struct Point { double X, Y; };                                            /* s7 */
struct Customer { int64_t Id; int64_t Balance; uint8_t Cold[240]; };      /* s8 hot-cold-split */
struct CustomerHot { int64_t Id; int64_t Balance; };
struct PaddedIndexes { uint8_t pad0[128]; int64_t Head; uint8_t pad1[120]; int64_t Tail; uint8_t pad2[120]; }; /* s14 */

int main(void)
{
    CHECK(sizeof(struct ByteIntByte) == 12 && offsetof(struct ByteIntByte, b) == 4 && offsetof(struct ByteIntByte, c) == 8, "byte/int/byte: b@4 c@8 size 12");
    CHECK(offsetof(struct ShortDoubleInt, b) == 8 && offsetof(struct ShortDoubleInt, c) == 16 && sizeof(struct ShortDoubleInt) == 24, "short/double/int: b@8 c@16 size 24");
    CHECK(offsetof(struct Wasteful, B) == 8 && offsetof(struct Wasteful, C) == 16 && offsetof(struct Wasteful, D) == 20 && offsetof(struct Wasteful, E) == 24 && sizeof(struct Wasteful) == 32, "Wasteful: 0/8/16/20/24 size 32");
    CHECK(offsetof(struct Compact, D) == 8 && offsetof(struct Compact, E) == 12 && offsetof(struct Compact, A) == 14 && offsetof(struct Compact, C) == 15 && sizeof(struct Compact) == 16, "Compact: 0/8/12/14/15 size 16");
    CHECK(sizeof(struct WastefulPacked) == 16 && offsetof(struct WastefulPacked, B) == 1, "Wasteful packed(1): size 16, B@1");
    CHECK(sizeof(struct FlagTimestampPacked) == 9 && offsetof(struct FlagTimestampPacked, Timestamp) == 1, "Flag/Timestamp packed(1): size 9, Timestamp@1");
    CHECK(sizeof(struct FlagTimestamp) == 16 && offsetof(struct FlagTimestamp, Timestamp) == 8, "Flag/Timestamp natural: size 16, Timestamp@8");
    CHECK(sizeof(struct LongByte) == 16 && sizeof(struct LongByte[1000]) == 16000, "long/byte: size 16, 1000 elements 16000 bytes");
    CHECK(sizeof(struct Particle) == 32, "Particle: size 32");
    CHECK(sizeof(struct Point) == 16, "Point: size 16");
    CHECK(sizeof(struct Customer) == 256 && sizeof(struct CustomerHot) == 16, "Customer 256, hot part 16");
    CHECK(offsetof(struct PaddedIndexes, Head) == 128 && offsetof(struct PaddedIndexes, Tail) == 256 && sizeof(struct PaddedIndexes) == 384, "PaddedIndexes: Head@128 Tail@256 size 384");
    return 0;
}
