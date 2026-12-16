// POND v9 PE LOADER - detects MZ and loads .text

int detect_pe(u8 *p){
  if(p[0]!='M' || p[1]!='Z') return 0;
  // e_lfanew at 0x3C
  u32 lfanew = *(u32*)(p+0x3C);
  if(lfanew > 512) return 0;
  u8 *pe = p + lfanew;
  if(pe[0]!='P' || pe[1]!='E') return 0;
  return 1;
}

void load_pe(u8 *src){
  u32 lfanew = *(u32*)(src+0x3C);
  u8 *pe = src + lfanew;
  u16 num_sections = *(u16*)(pe+6);
  u16 opt_size = *(u16*)(pe+20);
  u8 *sections = pe + 24 + opt_size;
  u32 entry = *(u32*)(pe+40); // AddressOfEntryPoint

  puts(9,"PE: MZ->PE lfanew sections entry",0x0C);
  hex32(9,15,lfanew); dec64(9,22,num_sections); hex32(9,26,entry);

  for(int i=0;i<num_sections&&i<8;i++){
    u8 *sec = sections + i*40;
    u32 vaddr = *(u32*)(sec+12);
    u32 vsize = *(u32*)(sec+8);
    u32 raw_ptr = *(u32*)(sec+20);
    u32 raw_sz = *(u32*)(sec+16);
    // load .text to 0x200000
    if(raw_sz>0 && raw_sz<8192){
      u8 *dst = (u8*)0x200000 + (vaddr % 0x1000);
      if(i==0) dst = (u8*)0x200000; // first section = code
      for(u32 j=0;j<raw_sz;j++) dst[j]=src[raw_ptr+j];
    }
  }
}

// update load_user_v8 to v9:
void load_user_v9(void){
  u8 *src=(u8*)0x2000;
  int fmt=detect_format(src);
  if(fmt==0){ puts(8,"FMT: RAW POND 103b",0x0B);
    u8 *dst=(u8*)0x200000; for(int i=0;i<4096;i++) dst[i]=src[i];
  } else if(fmt==1){ puts(8,"FMT: ELF LINUX",0x0E); load_elf(src);
  } else if(fmt==2){ 
    if(detect_pe(src)){ puts(8,"FMT: PE WINDOWS MZ->PE OK",0x0C); load_pe(src); }
    else { puts(8,"FMT: PE BAD",0x04); }
  } else { puts(8,"FMT: MACH-O",0x0D); }
}
