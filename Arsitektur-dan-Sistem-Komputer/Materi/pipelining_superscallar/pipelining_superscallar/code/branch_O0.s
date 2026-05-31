	.file	"branch.c"
	.text
	.globl	nilai_absolut
	.def	nilai_absolut;	.scl	2;	.type	32;	.endef
	.seh_proc	nilai_absolut
nilai_absolut:
	pushq	%rbp
	.seh_pushreg	%rbp
	movq	%rsp, %rbp
	.seh_setframe	%rbp, 0
	.seh_endprologue
	movl	%ecx, 16(%rbp)
	cmpl	$0, 16(%rbp)
	jns	.L2
	movl	16(%rbp), %eax
	negl	%eax
	jmp	.L3
.L2:
	movl	16(%rbp), %eax
.L3:
	popq	%rbp
	ret
	.seh_endproc
	.ident	"GCC: (GNU) 15.2.0"
