.PHONY: test check
test:
	python3 -m unittest discover -s tests -v
check: test
	python3 -m py_compile kali_clone.py install.py uninstall.py
	python3 tools/check_package.py
