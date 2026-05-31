	.file	"branch.c"
	.text
	.p2align 4
	.globl	nilai_absolut
	.def	nilai_absolut;	.scl	2;	.type	32;	.endef
	.seh_proc	nilai_absolut
nilai_absolut:
	.seh_endprologue
	movl	%ecx, %eax
	negl	%eax
	cmovs	%ecx, %eax
	ret
	.seh_endproc
	.ident	"GCC: (GNU) 15.2.0"
