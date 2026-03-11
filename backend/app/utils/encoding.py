def safe_encode_str(s):
    try:
        if isinstance(s, bytes):
            s = s.decode("utf-8", errors="replace")
        return str(s).encode("ascii", "replace").decode("ascii")
    except Exception:
        return repr(s)


def safe_print(msg):
    try:
        print(safe_encode_str(msg))
    except Exception:
        print(repr(msg))


def extract_exception_info(exc):
    exc_type = type(exc).__name__
    exc_args = []

    try:
        if hasattr(exc, "args") and exc.args:
            for arg in exc.args:
                try:
                    if isinstance(arg, str):
                        exc_args.append(safe_encode_str(arg))
                    elif isinstance(arg, bytes):
                        exc_args.append(safe_encode_str(arg.decode("utf-8", errors="replace")))
                    else:
                        try:
                            exc_args.append(safe_encode_str(str(arg)))
                        except UnicodeEncodeError:
                            try:
                                exc_args.append(safe_encode_str(repr(arg)))
                            except Exception:
                                exc_args.append("(unable to encode arg)")
                        except Exception:
                            exc_args.append("(unable to convert arg)")
                except Exception:
                    exc_args.append("(error encoding arg)")
    except Exception:
        pass

    msg = " ".join(exc_args) if exc_args else exc_type
    return exc_type, msg
