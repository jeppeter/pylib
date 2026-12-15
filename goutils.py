#! /usr/bin/env python


import extargsparse
import sys
import os
import logging
import re
import json
import subprocess
import traceback

sys.path.append(os.path.abspath(os.path.dirname(__file__)))
from loglib import set_logging,load_log_commandline
from strop import parse_int,dump_ints
from fileop import read_file,write_file


def gojsonstruct_handler(args,parser):
	set_logging(args)
	ins = read_file(args.input)
	sarr = re.split('\n',ins)
	outs = ''
	mexpr = re.compile('^\\s+([A-Z].*)\\s+(.*)$')
	for l in sarr:
		l = l.rstrip('\r\n')
		m = mexpr.findall(l)
		if m is not None and len(m) >0:
			cname = m[0][0]
			cname = cname.lower()
			outs += '%s `json:"%s"`\n'%(l,cname)
		else:
			outs += '%s\n'%(l)
	write_file(outs,args.output)
	sys.exit(0)
	return


def gobytes_handler(args,parser):
	set_logging(args)
	ins = read_file(args.input)
	outs = ''
	inval = []
	sarr = re.split('\n',ins)
	mexpr = re.compile('(0x)?([0-9a-f]+)',re.I)
	for l in sarr:
		l = l.rstrip('\n\r')
		m = mexpr.findall(l)
		if m is not None and len(m) > 0:
			for c in m:
				if len(c) >= 2:
					if len(c[0]) == 0:
						v = int(c[1],10)
					else:
						v = int(c[1],16)
					inval.append(v)

	outs = ''
	idx = 0
	lasti = 0
	outs = dump_ints(inval,'')
	write_file(outs,args.output)

	sys.exit(0)
	return


def main():
    commandline='''
    {
        "input|i" : null,
        "output|o" : null,
        "directory|D" : null,
        "gojsonstruct<gojsonstruct_handler>##to format go json struct##" : {
        	"$" : 0
        },
        "gobytes<gobytes_handler>##to catch from input to output with go ##" : {
        	"$" : 0
        }
    }
    '''
    parser = extargsparse.ExtArgsParse()
    load_log_commandline(parser)
    parser.load_command_line_string(commandline)
    parser.parse_command_line(None,parser)
    raise Exception('can not here for no command handle')
    return


if __name__ == '__main__':
    main()