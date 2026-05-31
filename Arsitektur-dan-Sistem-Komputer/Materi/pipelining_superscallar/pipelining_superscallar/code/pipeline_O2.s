	.file	"pipeline.c"
	.text
	.p2align 4
	.globl	hitung
	.def	hitung;	.scl	2;	.type	32;	.endef
	.seh_proc	hitung
hitung:
	.seh_endprologue
	leal	(%rcx,%rdx), %eax
	ret
	.seh_endproc
	.ident	"GCC: (GNU) 15.2.0"
