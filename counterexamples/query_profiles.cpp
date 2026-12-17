// Export a range through the existing canonical generator and query mode.
// Preserve independent.cpp so historical source hashes remain replayable.
#define main searchProgram
#include "independent.cpp"
#undef main

int main(int argc, char** argv) {
  if (argc != 5) return 2;
  char option[] = "--profile-range";
  char* args[] = {argv[0], argv[1], argv[2], option, argv[3], argv[4]};
  query_profile = true;
  return searchProgram(6, args);
}
