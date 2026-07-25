from modules import log_init

log = log_init('main')

log.d(0)
log.debug(0.5)

log.i(1)
log.info(1.5)

log.w(2)
log.warning(2.5)

log.e(3)
log.error(3.5)

log.c(4)
log.critical(4.5)

print("ok")
