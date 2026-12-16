// POND v8 LOADER - paste into kernel.c load_user()

int detect_format(u8 *p){
  if(p[0]==0x7F && p[1]=='E' && p[2]=='L' && p[3]=='F') return 1; // Linux/Android ELF
  if(p[0]=='M' && p[1]=='Z') return 2; // Windows PE
  if(p[0]==0xFE && p[1]==0xED && p[2]==0xFA && p[3]==0xCE) return 3; // Apple Mach-O
  return 0; // raw pond native like your current 103b
}

void load_elf(u8 *src){
  // i686 ELF32 minimal loader
  u32 e_entry = *(u32*)(src+24);
  u32 e_phoff = *(u32*)(src+28);
  u16 e_phnum = *(u16*)(src+42);
  puts(9,"ELF DETECTED: entry phoff phnum",0x0A);
  hex32(9,25,e_entry); hex32(9,34,e_phoff); dec64(9,43,e_phnum);
  
  for(int i=0;i<e_phnum;i++){
    u8 *ph = src + e_phoff + i*32;
    u32 p_type = *(u32*)(ph+0);
    u32 p_offset = *(u32*)(ph+4);
    u32 p_vaddr = *(u32*)(ph+8);
    u32 p_filesz = *(u32*)(ph+16);
    u32 p_memsz = *(u32*)(ph+20);
    if(p_type==1){ // PT_LOAD
      u8 *dst = (u8*)p_vaddr;
      if(p_vaddr < 0x100000) dst = (u8*)0x200000; // force to POND user space
      for(u32 j=0;j<p_filesz;j++) dst[j]=src[p_offset+j];
      for(u32 j=p_filesz;j<p_memsz;j++) dst[j]=0;
    }
  }
}

void load_user_v8(void){
  u8 *src=(u8*)0x2000;
  int fmt=detect_format(src);
  if(fmt==0){ puts(8,"FMT: RAW POND 103b -> 0x200000",0x0B); 
    u8 *dst=(u8*)0x200000; for(int i=0;i<4096;i++) dst[i]=src[i];
  } else if(fmt==1){ puts(8,"FMT: ELF LINUX -> POND",0x0E); load_elf(src);
  } else if(fmt==2){ puts(8,"FMT: PE WINDOWS -> TODO",0x0C);
  } else { puts(8,"FMT: MACH-O APPLE -> TODO",0x0D); }
}
