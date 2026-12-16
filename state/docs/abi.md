POND ABI TRANSLATION - OFF UNIX, RUNS UNIX

1. LINUX ELF (easiest, you already do it)
   - Detect: 0x7F 'E' 'L' 'F' at 0x2000
   - Load: parse program headers, copy segments to 0x200000
   - Syscalls: Linux does int 0x80 / syscall
     POND catches and translates:
     SYS_WRITE 1 -> your VGA putc
     SYS_TIME -> your pond_hash(raw,wall,prev) NOT gettimeofday
     So Linux binary thinks it's on Linux, but gets attested time

2. WINDOWS PE
   - Detect: 'M' 'Z' at 0x2000
   - Load: parse PE header, find .text
   - Syscalls: Windows does call ntdll!Nt*
     POND provides tiny ntdll.dll at 0x300000 that does int 0x80
     So .exe runs, thinks it's Windows

3. ANDROID / APPLE MACH-O
   - Detect: 0xFEEDFACE (Mach-O) or ELF with .note Android
   - Same loader, different syscall table

KEY: You don't implement all of Linux/Windows. You implement
     ~20 syscalls that 90% programs need:
     write, read, mmap, exit, time -> your attested time

IMAGE SIZES:
  v7: 32K img = 4.8K kernel 167172b0 + 27K FS (NOW)
  v8: 128K img = 8K kernel + 120K programs (Linux ELF)
  v9: 1M img = 15K kernel + 1009K FS (Windows+Android)

KERNEL STAYS <16K FOREVER - FS GROWS
