@Transactional                                          // RuntimeException and Error: rollback
public void a() { orderRepository.save(order); throw new IllegalStateException(); }

@Transactional                                          // checked exception: COMMIT!
public void b() throws IOException { orderRepository.save(order); throw new IOException(); }

@Transactional(rollbackFor = IOException.class)         // now: rollback
public void c() throws IOException { orderRepository.save(order); throw new IOException(); }
