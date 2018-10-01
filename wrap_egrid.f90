! DEL is a reserved word in python, so this module is necessary to
! make sure cglow del is initialized correctly.

subroutine wrap_egrid(e, de)

  use cglow, only: ener,del,nbins

  real, dimension(nbins), intent(out) :: e, de

  call egrid(ener, del, nbins)

  e = ener
  de = del

end subroutine wrap_egrid
